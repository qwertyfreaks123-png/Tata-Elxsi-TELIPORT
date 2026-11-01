#!/usr/bin/env python3
"""LagLens Round-1 idea-submission deck (plain-English, 9 slides) on the official TELIPORT template.

Input : base9.pptx (template cover + 8 copies of the template content slide; made with the pptx
        skill's add_slide.py) and rendered icon PNGs (ICON_DIR).
Output: ../Freaks_CS3_LagLens_Idea_Deck.pptx
"""
import os
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE, PP_PLACEHOLDER
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
BASE = HERE / "base9.pptx"
OUT = HERE.parent / "Freaks_CS3_LagLens_Idea_Deck.pptx"
ICON_DIR = Path(os.environ.get("ICON_DIR", "icons"))

NAVY = RGBColor(0x0B, 0x3A, 0x66)
BRAND = RGBColor(0x00, 0x8E, 0xD0)
CYAN = RGBColor(0x7F, 0xD3, 0xF7)
TINT = RGBColor(0xEC, 0xF6, 0xFC)
ORANGE = RGBColor(0xE8, 0x7A, 0x12)
ORANGE_TINT = RGBColor(0xFD, 0xF1, 0xE4)
RED = RGBColor(0xC0, 0x39, 0x2B)
RED_TINT = RGBColor(0xFB, 0xEC, 0xEA)
GREEN = RGBColor(0x1E, 0x8E, 0x4E)
GREEN_TINT = RGBColor(0xE8, 0xF6, 0xEE)
GREY_TINT = RGBColor(0xF2, 0xF4, 0xF6)
TEXT = RGBColor(0x1F, 0x29, 0x33)
MUTED = RGBColor(0x5B, 0x67, 0x70)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Calibri"
TOTAL = 9


# ---------- helpers ----------
def run(p, text, size, bold=False, color=TEXT, italic=False):
    r = p.add_run()
    r.text = text
    f = r.font
    f.size, f.bold, f.italic, f.name = Pt(size), bold, italic, FONT
    f.color.rgb = color
    return r


def tb(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, margin=0.05, name=None):
    """paras: list of (runs, opts); runs: list of (text, size, bold, color[, italic])."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        box.name = name
    tf = box.text_frame
    tf.word_wrap, tf.auto_size, tf.vertical_anchor = True, None, anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(margin))
    for i, (runs, opts) in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = opts.get("align", PP_ALIGN.LEFT)
        p.space_after = Pt(opts.get("after", 0))
        p.line_spacing = opts.get("spacing", 1.0)
        for r in runs:
            run(p, r[0], r[1], r[2], r[3], r[4] if len(r) > 4 else False)
    return box


def P(text, size, bold=False, color=TEXT, italic=False, **opts):
    return ([(text, size, bold, color, italic)], opts)


def shape(slide, kind, x, y, w, h, fill, line=None, radius=0.08, name=None):
    s = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        s.name = name
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb, s.line.width = line, Pt(1.25)
    s.shadow.inherit = False
    return s


def card(slide, x, y, w, h, fill=TINT, line=None, name=None, radius=0.08):
    return shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill, line, radius, name)


def icon(slide, name, color, x, y, size):
    path = ICON_DIR / f"{name}_{color}.png"
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(size), Inches(size))
    pic.name = f"Icon {name}"
    return pic


def icon_circle(slide, name, x, y, d, fill=BRAND, color="white", pad=0.24):
    shape(slide, MSO_SHAPE.OVAL, x, y, d, d, fill, name=f"Circle {name}")
    inner = d * (1 - 2 * pad)
    icon(slide, name, color, x + d * pad, y + d * pad, inner)


def pill(slide, x, y, w, h, text, fill, size=12, color=WHITE):
    s = card(slide, x, y, w, h, fill, radius=0.5, name=f"Pill {text[:20]}")
    tf = s.text_frame
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, 0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run(p, text, size, True, color)
    return s


def arrow(slide, x1, y1, x2, y2, color=NAVY, width=2.0, dashed=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb, c.line.width = color, Pt(width)
    ln = c.line._get_or_add_ln()
    if dashed:
        dash = etree.SubElement(ln, qn("a:prstDash"))
        dash.set("val", "dash")
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle"); tail.set("w", "med"); tail.set("len", "med")
    return c


def header(slide, n, title, kicker):
    for s in list(slide.shapes):
        if s.is_placeholder and s.placeholder_format.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE):
            s.left, s.top, s.width, s.height = Inches(0.6), Inches(0.92), Inches(12.1), Inches(0.62)
            tf = s.text_frame
            tf.word_wrap, tf.vertical_anchor = True, MSO_ANCHOR.MIDDLE
            for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
                setattr(tf, side, 0)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run(p, title, 30, True, NAVY)
        elif s.is_placeholder:
            s._element.getparent().remove(s._element)
    tb(slide, 0.6, 1.52, 12.1, 0.5, [P(kicker, 16, False, MUTED)], margin=0, name="Kicker")
    tb(slide, 0.6, 7.08, 6.0, 0.3, [P("LagLens · Team Freaks · TELIPORT S4 Case Study 3", 10, False, MUTED)],
       margin=0, name="Footer left")
    tb(slide, 10.7, 7.08, 2.0, 0.3, [P(f"{n} / {TOTAL}", 10, False, MUTED, align=PP_ALIGN.RIGHT)],
       margin=0, name="Footer right")


# ---------- slides ----------
def cover(s):
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        if sh.name == "Title 1" and not sh.is_placeholder:
            sh.left, sh.width = Inches(3.67), Inches(6.0)
            sh.text_frame.word_wrap = False
            sh.text_frame.paragraphs[0].runs[0].text = "Case Study No. 3"
            for extra in sh.text_frame.paragraphs[0].runs[1:]:
                extra.text = ""
        elif sh.is_placeholder and sh.placeholder_format.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE):
            sh.text_frame.paragraphs[0].runs[0].text = "Team Freaks"
        elif sh.is_placeholder:
            sh.left, sh.top, sh.width, sh.height = Inches(2.2), Inches(3.95), Inches(8.95), Inches(1.95)
            tf = sh.text_frame
            tf.word_wrap = True
            lines = [
                ("LagLens", 22, True, NAVY, False),
                ("Finds out why your internet is slow, and fixes the problem at its source", 15, False, NAVY, True),
                ("Uma Sai Sri Masina (Team Lead) · 2023000511 · B.Tech CSE (Cyber Security), 4th year", 13, False, TEXT, False),
                ("Movva Chenna Kesav · 2023000452 · B.Tech CSE (AI & ML), 4th year", 13, False, TEXT, False),
                ("GITAM (Gandhi Institute of Technology and Management), Visakhapatnam", 13, False, TEXT, False),
            ]
            for i, (t, size, bold, color, ital) in enumerate(lines):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.alignment = PP_ALIGN.CENTER
                p.space_after = Pt(6 if i == 1 else 2)
                run(p, t, size, bold, color, ital)


def slide_problem(s):
    header(s, 2, "One connection, four people, one frustrating evening",
           "Imagine a family sharing one home broadband connection at 8 pm.")
    acts = [
        ("video", "Office meeting", "Needs a steady, instant connection", "Video freezes", RED),
        ("download", "Large download", "Takes as much bandwidth as it can", "Causes the slowdown", ORANGE),
        ("tv", "Movie streaming", "Needs steady speed; short delays are fine", "Plays fine", GREEN),
        ("game", "Online game", "Needs an instant response to every move", "Lags", RED),
    ]
    w, gap, x0, y = 2.85, (12.1 - 4 * 2.85) / 3, 0.6, 2.2
    for i, (ic, name, need, status, col) in enumerate(acts):
        x = x0 + i * (w + gap)
        card(s, x, y, w, 2.45, TINT, name=f"Activity {name}")
        icon_circle(s, ic, x + w / 2 - 0.4, y + 0.18, 0.8)
        tb(s, x + 0.1, y + 1.05, w - 0.2, 0.4, [P(name, 17, True, NAVY, align=PP_ALIGN.CENTER)])
        tb(s, x + 0.15, y + 1.42, w - 0.3, 0.48, [P(need, 13, False, TEXT, align=PP_ALIGN.CENTER)])
        pill(s, x + 0.35, y + 2.0, w - 0.7, 0.32, status, col, 12)

    card(s, 0.6, 4.78, 7.45, 2.15, TINT, name="Why it happens")
    icon_circle(s, "truck", 0.85, 5.0, 0.8, NAVY)
    tb(s, 1.85, 4.92, 6.05, 2.0, [
        P("Why it happens", 17, True, NAVY, after=4),
        P("Internet data waits in a line before it is sent. A large download fills that line, so the "
          "meeting and the game get stuck behind it, like cars stuck behind a slow truck on a single-lane road.",
          14, False, TEXT, after=4),
        P("And sometimes the broadband is fine: the real cause is weak Wi-Fi or one device hogging it.",
          14, True, RED),
    ])
    card(s, 8.25, 4.78, 4.45, 2.15, NAVY, name="Stat")
    tb(s, 8.45, 4.88, 4.1, 0.75, [P("41 of 47 homes", 30, True, CYAN)], anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 8.45, 5.6, 4.1, 1.0, [P("in a research study hit a Wi-Fi slowdown at least once. "
                                   "The broadband line is not always the problem.", 14, False, WHITE)])
    tb(s, 8.45, 6.55, 4.1, 0.32, [P("[1] Wi-Fi bottleneck study, arXiv:2311.05499", 10, False, CYAN)])


def slide_gap(s):
    header(s, 3, "Why today's solutions are not enough",
           "Most tools try to speed things up without first asking where the problem actually is.")
    items = [
        ("rules", "Fixed priority rules",
         "Rules such as 'games first' are set once. They cannot tell that, right now, the office meeting matters more."),
        ("line", "Only the broadband line is managed",
         "If the delay comes from weak Wi-Fi or one struggling device, these tools cannot see it, so they cannot fix it."),
        ("ban", "Changes are never checked",
         "A setting stays in place even when it made things worse. Nothing measures whether it helped."),
        ("hidden", "Little visibility for users",
         "Built-in 'smart' features rarely explain what they changed, so users cannot tell whether they worked."),
    ]
    w, h = 5.95, 1.85
    for i, (ic, title, body) in enumerate(items):
        x = 0.6 + (i % 2) * (w + 0.2)
        y = 2.2 + (i // 2) * (h + 0.2)
        card(s, x, y, w, h, RED_TINT, name=f"Gap {title}")
        icon_circle(s, ic, x + 0.25, y + 0.3, 0.75, RED)
        tb(s, x + 1.2, y + 0.2, w - 1.35, h - 0.3, [P(title, 17, True, RED, after=4), P(body, 14, False, TEXT)])
    card(s, 0.6, 6.3, 12.1, 0.7, NAVY, name="Missing step")
    box = tb(s, 0.8, 6.3, 11.7, 0.7, [([("The missing step: ", 18, True, CYAN),
                                         ("find out ", 18, False, WHITE), ("where", 18, True, ORANGE),
                                         (" the delay comes from, then fix it there.", 18, False, WHITE)],
                                        {"align": PP_ALIGN.CENTER})], anchor=MSO_ANCHOR.MIDDLE)


def slide_solution(s):
    header(s, 4, "Our solution: LagLens",
           "LagLens doesn't just make your internet faster. It finds out why it is slow and fixes the problem at its source.")
    card(s, 0.6, 2.2, 4.25, 3.9, NAVY, name="What is LagLens")
    tb(s, 0.85, 2.38, 3.8, 3.6, [
        P("What is LagLens?", 19, True, CYAN, after=8),
        P("A smart traffic manager for the home router.", 15, True, WHITE, after=8),
        P("It watches how every device and activity is doing, finds the real source of a slowdown, "
          "and fixes it where it starts.", 15, False, WHITE, after=8),
        P("It runs on the home router and the Wi-Fi access point.", 15, False, WHITE, after=8),
        P("No app or software is needed on phones, laptops or TVs.", 15, False, CYAN),
    ])
    tiles = [
        ("search", "Finds the real cause",
         "Tells apart a busy broadband line, weak Wi-Fi, a struggling device, or one device using too much bandwidth.", ORANGE),
        ("target", "Knows what matters now",
         "Recognises activities such as meetings, games and downloads, and follows requests like 'prioritise my call for 1 hour'.", BRAND),
        ("sliders", "Fixes it in the right place",
         "Adjusts internet priority, shares Wi-Fi airtime fairly between devices, or moves heavy downloads to a second connection.", BRAND),
        ("undo", "Proves it helped",
         "Tests every change. Keeps it if performance improves; otherwise it restores the previous settings automatically.", ORANGE),
    ]
    w, h = 3.75, 1.85
    for i, (ic, title, body, col) in enumerate(tiles):
        x = 5.05 + (i % 2) * (w + 0.1)
        y = 2.2 + (i // 2) * (h + 0.2)
        card(s, x, y, w, h, TINT if col == BRAND else ORANGE_TINT, name=f"Tile {title}")
        icon_circle(s, ic, x + 0.18, y + 0.2, 0.62, col)
        tb(s, x + 0.9, y + 0.2, w - 1.0, 0.45, [P(title, 16, True, NAVY)], anchor=MSO_ANCHOR.MIDDLE)
        tb(s, x + 0.18, y + 0.88, w - 0.3, h - 0.95, [P(body, 13, False, TEXT)])
    card(s, 0.6, 6.3, 12.1, 0.7, GREEN_TINT, name="Privacy")
    icon(s, "lock", "green", 0.85, 6.43, 0.44)
    tb(s, 1.45, 6.3, 11.1, 0.7, [([("Privacy by design: ", 15, True, GREEN),
                                    ("LagLens looks only at the size and timing of data, never at what is inside it. "
                                     "Nothing is decrypted.", 15, False, TEXT)], {})], anchor=MSO_ANCHOR.MIDDLE)


def slide_how(s):
    header(s, 5, "How LagLens works", "A continuous six-step loop that runs on the home router")
    steps = [
        ("eye", "1. Monitor", "Measures delay and traffic for every device, without reading content"),
        ("brain", "2. Understand", "Recognises each activity: meeting, game, movie or download"),
        ("search", "3. Find the source", "Pinpoints the cause: broadband, Wi-Fi, a device or a heavy user"),
        ("scale", "4. Decide", "Chooses what to protect, within safe limits so nothing is blocked"),
        ("sliders", "5. Apply", "Adjusts internet priority, Wi-Fi airtime or which connection to use"),
        ("verify", "6. Verify", "Keeps the change if it helped; undoes it if it did not"),
    ]
    w, gap, y = 1.9, (12.1 - 6 * 1.9) / 5, 2.2
    for i, (ic, title, body) in enumerate(steps):
        x = 0.6 + i * (w + gap)
        unique = i in (2, 5)
        icon_circle(s, ic, x + w / 2 - 0.47, y, 0.94, ORANGE if unique else BRAND)
        tb(s, x, y + 1.02, w, 0.38, [P(title, 16, True, ORANGE if unique else NAVY, align=PP_ALIGN.CENTER)])
        tb(s, x, y + 1.4, w, 0.9, [P(body, 12.5, False, TEXT, align=PP_ALIGN.CENTER)])
        if unique:
            pill(s, x + 0.12, y + 2.33, w - 0.24, 0.28, "Unique to LagLens", ORANGE, 10.5)
        if i < 5:
            arrow(s, x + w / 2 + 0.52, y + 0.47, x + w + gap + w / 2 - 0.52, y + 0.47, NAVY, 2.0)
    arrow(s, 0.6 + 5 * (w + gap) + w / 2, y + 2.75, 0.6 + w / 2, y + 2.75, MUTED, 1.5, dashed=True)
    tb(s, 4.5, y + 2.78, 4.3, 0.3, [P("Repeats continuously", 12, False, MUTED, True, align=PP_ALIGN.CENTER)])

    tb(s, 0.6, 5.42, 12.1, 0.38, [P("Example: a large download starts during the office meeting", 16, True, NAVY)])
    ex = [
        ("Detects", "The meeting's delay is rising, and the laptop's download is filling the broadband line."),
        ("Acts", "Gives the meeting priority. The download keeps going at a slightly lower speed."),
        ("Checks", "Meeting delay back to normal? Keep the change. If not, undo it automatically."),
    ]
    w3 = (12.1 - 2 * 0.35) / 3
    for i, (t, body) in enumerate(ex):
        x = 0.6 + i * (w3 + 0.35)
        card(s, x, 5.82, w3, 1.15, TINT, name=f"Example {t}")
        tb(s, x + 0.15, 5.87, w3 - 0.3, 1.05, [P(t, 14, True, BRAND, after=2), P(body, 13, False, TEXT)])
        if i < 2:
            arrow(s, x + w3 + 0.04, 6.4, x + w3 + 0.31, 6.4, NAVY, 2.0)


def slide_diff(s):
    header(s, 6, "What makes LagLens different", "Conventional traffic management compared with LagLens")
    rows = [
        ("", "Conventional traffic management", "LagLens"),
        ("Where it looks", "Only the broadband connection", "The broadband line, the Wi-Fi and every device"),
        ("How it decides", "Fixed rules, set once", "Recognises the current activity and follows your requests"),
        ("What it can adjust", "Internet priority only", "Internet priority, Wi-Fi airtime per device, and which connection to use"),
        ("After a change", "Never checked", "Measured, and undone automatically if it did not help"),
        ("When unsure", "Guesses", "Makes no change and keeps normal priority"),
        ("Privacy", "Some tools inspect website or app details", "Uses only the size and timing of data; never decrypts"),
    ]
    tshape = s.shapes.add_table(len(rows), 3, Inches(0.6), Inches(2.2), Inches(12.1), Inches(3.85))
    tshape.name = "Comparison table"
    t = tshape.table
    for i, wdt in enumerate((2.6, 4.2, 5.3)):
        t.columns[i].width = Inches(wdt)
    for r, row in enumerate(rows):
        t.rows[r].height = Inches(0.55)
        for c, val in enumerate(row):
            cell = t.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.12)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r == 0:
                cell.fill.fore_color.rgb = (NAVY, MUTED, ORANGE)[c]
                size, bold, color = 15, True, WHITE
            else:
                cell.fill.fore_color.rgb = (WHITE, GREY_TINT, ORANGE_TINT)[c]
                size, bold, color = (14, True, NAVY) if c == 0 else ((14, False, MUTED) if c == 1 else (14, True, TEXT))
            p = cell.text_frame.paragraphs[0]
            cell.text_frame.word_wrap = True
            if c == 2 and r > 0:
                run(p, "✓  ", size, True, GREEN)
            elif c == 1 and r > 0:
                run(p, "✗  ", size, True, RED)
            run(p, val, size, bold, color)
    tblPr = t._tbl.tblPr
    tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")
    card(s, 0.6, 6.25, 12.1, 0.75, TINT, name="Accountable AI")
    icon_circle(s, "brain", 0.78, 6.33, 0.58, BRAND)
    tb(s, 1.5, 6.25, 11.1, 0.75, [([("Smart, but accountable: ", 15, True, NAVY),
                                     ("every AI-based decision is compared with a simple rule-based method, "
                                      "and AI is kept only where it does better.", 15, False, TEXT)], {})],
       anchor=MSO_ANCHOR.MIDDLE)


def slide_feasible(s):
    header(s, 7, "Feasible with today's technology",
           "Built on proven open-source software, and planned for testing in a real home with two broadband connections.")
    # architecture (left)
    tb(s, 0.6, 2.12, 6.9, 0.32, [P("How the pieces fit together", 15, True, NAVY)])
    devices = [("laptop", "Meeting"), ("tv", "Movies"), ("game", "Game"), ("phone", "Phone"), ("plug", "Smart devices")]
    for i, (ic, label) in enumerate(devices):
        x = 0.75 + i * 0.98
        icon_circle(s, ic, x + 0.15, 2.5, 0.52, BRAND)
        tb(s, x - 0.1, 3.03, 1.02, 0.28, [P(label, 10.5, False, TEXT, align=PP_ALIGN.CENTER)])
    arrow(s, 3.0, 3.33, 3.0, 3.5, NAVY, 2.0)
    box = card(s, 0.6, 3.52, 4.8, 0.62, WHITE, line=BRAND, name="Access point")
    icon(s, "wifi", "brand", 0.75, 3.62, 0.42)
    tb(s, 1.28, 3.52, 4.05, 0.62, [P("Wi-Fi access point (OpenWrt)", 14, True, NAVY),
                                    P("shares Wi-Fi airtime fairly between devices", 11.5, False, MUTED)],
       anchor=MSO_ANCHOR.MIDDLE)
    arrow(s, 3.0, 4.15, 3.0, 4.33, NAVY, 2.0)
    card(s, 0.6, 4.35, 4.8, 0.78, NAVY, name="LagLens brain")
    icon(s, "brain", "white", 0.75, 4.5, 0.46)
    tb(s, 1.3, 4.35, 4.05, 0.78, [P("LagLens brain (on the router)", 14, True, WHITE),
                                   P("monitor · understand · find the source · decide · apply · verify", 11.5, False, CYAN)],
       anchor=MSO_ANCHOR.MIDDLE)
    card(s, 5.7, 4.35, 1.8, 0.78, WHITE, line=ORANGE, name="Dashboard")
    tb(s, 5.72, 4.35, 1.76, 0.78, [P("Dashboard and 'Boost' app", 12, True, ORANGE, align=PP_ALIGN.CENTER)],
       anchor=MSO_ANCHOR.MIDDLE)
    arrow(s, 5.42, 4.74, 5.68, 4.74, ORANGE, 1.75)
    arrow(s, 2.0, 5.14, 2.0, 5.32, NAVY, 2.0)
    arrow(s, 4.0, 5.14, 4.0, 5.32, NAVY, 2.0)
    for x, label in ((0.6, "Broadband 1: Jio, 30 Mbps"), (3.05, "Broadband 2: Airtel, 40 Mbps")):
        card(s, x, 5.34, 2.35, 0.5, GREY_TINT, name=label)
        tb(s, x, 5.34, 2.35, 0.5, [P(label, 12, True, NAVY, align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
    icon(s, "globe", "brand", 5.75, 5.36, 0.44)
    tb(s, 6.25, 5.34, 1.3, 0.5, [P("Internet", 13, True, NAVY)], anchor=MSO_ANCHOR.MIDDLE)
    arrow(s, 5.42, 5.59, 5.72, 5.59, NAVY, 1.75)

    # status (right)
    card(s, 7.75, 2.12, 4.95, 4.0, TINT, name="Status")
    groups = [
        ("check", "green", "Done (design stage)", GREEN, [
            ("Architecture and decision logic", 1),
            ("A test network that recreates a home on one computer (set-up checked)", 2),
            ("A tool that separates home delay from internet delay (tested on sample data)", 2),
        ]),
        ("rocket", "brand", "Next: Round 2 build", BRAND, [
            ("Router software, Wi-Fi control and safety checks", 1),
            ("Activity recognition and speed estimation", 1),
            ("Dashboard and 'Boost' app", 1),
        ]),
        ("target", "orange", "To be measured", ORANGE, [
            ("All performance targets, against no traffic management and standard methods", 2),
        ]),
    ]
    y = 2.2
    line_h = 0.2
    for ic, col_name, title, col, items in groups:
        icon(s, ic, col_name, 7.92, y + 0.04, 0.28)
        tb(s, 8.28, y, 4.35, 0.34, [P(title, 13.5, True, col)], anchor=MSO_ANCHOR.MIDDLE, margin=0.02)
        y += 0.34
        for text, lines in items:
            tb(s, 8.28, y, 4.35, line_h * lines + 0.04,
               [([("•  ", 11.5, True, col), (text, 11.5, False, TEXT)], {})], margin=0.02)
            y += line_h * lines + 0.03
        y += 0.05
    tb(s, 7.92, y, 4.7, 0.5, [P("Cost: one Wi-Fi router (about ₹4,400 to ₹5,500). Everything else is free, "
                                        "open-source software or equipment we already own.", 11, True, MUTED)], margin=0.02)

    # plan (bottom)
    plan = [("Week 0", "Set up the router and test home"), ("Week 1", "Test network and baselines"),
            ("Week 2", "Activity recognition, speed estimation"), ("Week 3", "Find-the-source, Wi-Fi control, safety"),
            ("Week 4", "Full tests and demo")]
    w = (12.1 - 4 * 0.12) / 5
    for i, (wk, txt) in enumerate(plan):
        x = 0.6 + i * (w + 0.12)
        card(s, x, 6.25, w, 0.75, NAVY if i == 0 else BRAND, name=f"Plan {wk}")
        tb(s, x + 0.08, 6.25, w - 0.16, 0.75, [P(wk, 12.5, True, CYAN if i == 0 else WHITE),
                                               P(txt, 11.5, False, WHITE)], anchor=MSO_ANCHOR.MIDDLE)


def slide_impact(s):
    header(s, 8, "Expected impact: the same evening, with LagLens",
           "Expected behaviour based on our design. All figures below are targets we will measure in Round 2.")
    before = ["The meeting freezes when the download starts", "The game lags at the worst moment",
              "Nobody knows why it is slow", "Settings are changed by guesswork"]
    after = ["The meeting stays smooth; the download keeps going, a little slower", "The game stays responsive",
             "Shows the cause, for example 'large download on the laptop'",
             "Every change is checked and undone if it does not help"]
    cw = 3.7
    for col, (title, items, fill, tint, ic) in enumerate((
            ("Without LagLens", before, RED, RED_TINT, "xmark"),
            ("With LagLens (expected)", after, GREEN, GREEN_TINT, "check"))):
        x = 0.6 + col * (cw + 0.2)
        pill(s, x, 2.2, cw, 0.45, title, fill, 15)
        for i, t in enumerate(items):
            y = 2.78 + i * 0.64
            card(s, x, y, cw, 0.56, tint, name=f"{title} {i}")
            icon(s, ic, "red" if col == 0 else "green", x + 0.12, y + 0.13, 0.3)
            tb(s, x + 0.5, y, cw - 0.58, 0.56, [P(t, 12.5, False, TEXT)], anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 0.6, 5.42, 7.6, 0.33, [P("Targets we will measure (not yet achieved)", 14, True, ORANGE)])
    targets = [("< 30 ms", "extra meeting delay during a large download"), ("≥ 90%", "of normal download speed kept"),
               ("0", "activities blocked completely"), ("< 5 s", "to adapt when internet speed drops")]
    tw = (7.6 - 3 * 0.15) / 4
    for i, (num, label) in enumerate(targets):
        x = 0.6 + i * (tw + 0.15)
        card(s, x, 5.8, tw, 1.2, ORANGE_TINT, line=ORANGE, name=f"Target {num}")
        tb(s, x + 0.05, 5.82, tw - 0.1, 0.5, [P(num, 24, True, NAVY, align=PP_ALIGN.CENTER)], anchor=MSO_ANCHOR.MIDDLE)
        tb(s, x + 0.08, 6.3, tw - 0.16, 0.66, [P(label, 11, False, TEXT, align=PP_ALIGN.CENTER)])

    card(s, 8.45, 2.2, 4.25, 4.8, TINT, name="Who benefits")
    tb(s, 8.65, 2.28, 3.9, 0.4, [P("Who benefits", 17, True, NAVY)])
    who = [("users", "Families", "Calls, games and movies work well at the same time"),
           ("graduation", "Remote workers and students", "Reliable meetings and online classes"),
           ("game", "Gamers", "Less lag during busy hours"),
           ("tower", "Internet providers", "See the real cause of a slowdown; can mean fewer support calls and technician visits"),
           ("industry", "Router makers", "A ready add-on for home routers")]
    y = 2.75
    for ic, name, body in who:
        icon_circle(s, ic, 8.65, y + 0.05, 0.5, BRAND)
        tb(s, 9.27, y - 0.02, 3.35, 0.85, [P(name, 13.5, True, NAVY), P(body, 11.5, False, TEXT)])
        y += 0.84


def slide_future(s):
    header(s, 9, "Where LagLens goes next",
           "From a home prototype to a feature that internet providers can offer to every customer")
    tiles = [
        ("router", "Ready for operator routers",
         "Designed to run on operator router platforms such as RDK-B and prplOS, and to be managed remotely "
         "through industry standards (TR-181 and TR-369)."),
        ("arrows", "Smarter use of a second connection",
         "Moves heavy downloads to a backup line, such as a phone hotspot, within a set data budget."),
        ("signal", "Next-generation Wi-Fi",
         "Extends the same approach to newer Wi-Fi 6E and Wi-Fi 7 devices that use several bands at once."),
        ("bulb", "Learns each home",
         "Improves its activity recognition over time from simple user feedback."),
    ]
    w = (12.1 - 3 * 0.2) / 4
    for i, (ic, title, body) in enumerate(tiles):
        x = 0.6 + i * (w + 0.2)
        card(s, x, 2.2, w, 2.75, TINT, name=f"Future {title}")
        icon_circle(s, ic, x + 0.2, 2.38, 0.66, BRAND)
        tb(s, x + 0.15, 3.12, w - 0.3, 0.6, [P(title, 15, True, NAVY)])
        tb(s, x + 0.15, 3.7, w - 0.3, 1.2, [P(body, 12.5, False, TEXT)])
    card(s, 0.6, 5.2, 12.1, 1.45, NAVY, name="Conclusion")
    tb(s, 0.8, 5.22, 11.7, 1.4, [
        P("LagLens doesn't just make your internet faster.", 24, True, WHITE, align=PP_ALIGN.CENTER, after=4),
        ([("It finds out ", 24, True, WHITE), ("why", 24, True, ORANGE),
          (" your internet is slow and fixes the problem at its source.", 24, True, CYAN)], {"align": PP_ALIGN.CENTER}),
    ], anchor=MSO_ANCHOR.MIDDLE)
    tb(s, 0.6, 6.72, 12.1, 0.32, [P("Team Freaks · Uma Sai Sri Masina · Movva Chenna Kesav · GITAM, Visakhapatnam",
                                     12, False, MUTED, align=PP_ALIGN.CENTER)])


def main():
    prs = Presentation(str(BASE))
    slides = list(prs.slides)
    assert len(slides) == 9, len(slides)
    cover(slides[0])
    for fn, sl in zip((slide_problem, slide_gap, slide_solution, slide_how, slide_diff,
                       slide_feasible, slide_impact, slide_future), slides[1:]):
        fn(sl)
    prs.core_properties.title = "LagLens: idea submission (TELIPORT S4, Case Study 3)"
    prs.core_properties.author = "Team Freaks"
    prs.save(str(OUT))
    print(OUT)


if __name__ == "__main__":
    main()
