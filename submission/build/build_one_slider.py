#!/usr/bin/env python3
"""LagLens Round-1 one-slider (plain-English) on the official TELIPORT template: cover + one content slide.

Reuses the drawing helpers from build_deck_v2.py. Needs ICON_DIR (rendered icon PNGs).
Output: ../Freaks_CS3_LagLens_Round1.pptx
"""
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import PP_PLACEHOLDER
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from build_deck_v2 import (BRAND, CYAN, GREEN, GREEN_TINT, GREY_TINT, MUTED, NAVY, ORANGE, ORANGE_TINT, RED,
                           RED_TINT, TEXT, TINT, WHITE, P, arrow, card, icon, icon_circle, pill, run, tb)

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent.parent / "problems" / "Teliport S4_Submission Template.pptx"
OUT = HERE.parent / "Freaks_CS3_LagLens_Round1.pptx"

MEMBERS = [
    ("Uma Sai Sri Masina (Team Lead)", "2023000511", "B.Tech CSE (Cyber Security), 4th year"),
    ("Movva Chenna Kesav", "2023000452", "B.Tech CSE (AI & ML), 4th year"),
]
COLLEGE = "GITAM (Gandhi Institute of Technology and Management), Visakhapatnam"
MESSAGE = ("LagLens doesn't just prioritise internet traffic. ",
           "It finds what's causing the lag and intelligently fixes it at the source.")


def label(slide, x, y, text, color):
    tb(slide, x, y, 6.0, 0.26, [P(text, 10.5, True, color)], margin=0)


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
            lines = [("LagLens", 22, True, NAVY, False),
                     ("Finds what's causing the lag, and fixes it at the source", 15, False, NAVY, True)]
            lines += [(f"{n} · {r} · {b}", 13, False, TEXT, False) for n, r, b in MEMBERS]
            lines += [(COLLEGE, 13, False, TEXT, False)]
            for i, (t, size, bold, color, ital) in enumerate(lines):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.alignment = PP_ALIGN.CENTER
                p.space_after = Pt(6 if i == 1 else 2)
                run(p, t, size, bold, color, ital)


def content(s):
    # title band between the two logos; remove the empty body placeholder
    for sh in list(s.shapes):
        if sh.is_placeholder and sh.placeholder_format.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE):
            sh.left, sh.top, sh.width, sh.height = Inches(2.75), Inches(0.08), Inches(9.45), Inches(0.5)
            tf = sh.text_frame
            tf.word_wrap, tf.vertical_anchor = True, MSO_ANCHOR.MIDDLE
            for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
                setattr(tf, side, 0)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            run(p, "LagLens: an intelligent home network manager", 26, True, NAVY)
        elif sh.is_placeholder:
            sh._element.getparent().remove(sh._element)
    tb(s, 2.75, 0.56, 9.45, 0.3, [P("Case Study 3 · Adaptive QoS Engine for Mixed Home Broadband Traffic · Team Freaks, "
                                    "GITAM Visakhapatnam", 12, False, MUTED, align=PP_ALIGN.CENTER)],
       margin=0, anchor=MSO_ANCHOR.MIDDLE)

    # central message
    card(s, 0.3, 0.95, 12.73, 0.56, NAVY, radius=0.12, name="Central message")
    tb(s, 0.45, 0.95, 12.45, 0.56, [([(MESSAGE[0], 16, True, WHITE), (MESSAGE[1], 16, True, CYAN)],
                                      {"align": PP_ALIGN.CENTER})], anchor=MSO_ANCHOR.MIDDLE)

    # A. problem
    x, y, w, h = 0.3, 1.63, 3.75, 2.2
    card(s, x, y, w, h, RED_TINT, name="Problem")
    label(s, x + 0.15, y + 0.08, "THE PROBLEM", RED)
    tb(s, x + 0.15, y + 0.3, w - 0.3, 0.34, [P("One connection, many activities", 15, True, NAVY)], margin=0)
    acts = [("video", "Video call", "freezes"), ("game", "Online game", "lags"),
            ("tv", "Movie", "buffers"), ("download", "Big download", "hogs the line")]
    for i, (ic, what, status) in enumerate(acts):
        cx = x + 0.15 + (i % 2) * 1.78
        cy = y + 0.72 + (i // 2) * 0.55
        icon_circle(s, ic, cx, cy, 0.44, RED if i < 3 else ORANGE)
        tb(s, cx + 0.5, cy - 0.03, 1.25, 0.5, [P(what, 12, True, TEXT), P(status, 11.5, False, RED if i < 3 else ORANGE)],
           margin=0)
    tb(s, x + 0.15, y + 1.83, w - 0.3, 0.36,
       [P("Today's tools: fixed rules, broadband line only.", 11.5, True, TEXT)], margin=0)

    # B + C. solution and workflow
    x, w = 4.2, 8.83
    card(s, x, y, w, h, TINT, name="Solution")
    label(s, x + 0.18, y + 0.08, "OUR SOLUTION: HOW LAGLENS WORKS", BRAND)
    tb(s, x + 0.18, y + 0.3, w - 0.36, 0.34,
       [P("Runs on the home router as a continuous loop. It finds where the lag starts, then fixes it there.",
          13.5, True, NAVY)], margin=0)
    steps = [("eye", "Monitor", "Watches delay on every device", False),
             ("brain", "Understand", "Recognises each activity", False),
             ("search", "Locate the problem", "Broadband, Wi-Fi or a device?", True),
             ("sliders", "Adapt", "Fixes it where it starts", False),
             ("verify", "Verify", "Keeps what helps, undoes the rest", True)]
    sw, gap = 1.55, (w - 0.36 - 5 * 1.55) / 4
    for i, (ic, title, body, key) in enumerate(steps):
        sx = x + 0.18 + i * (sw + gap)
        icon_circle(s, ic, sx + sw / 2 - 0.33, y + 0.72, 0.66, ORANGE if key else BRAND)
        tb(s, sx - 0.12, y + 1.41, sw + 0.24, 0.3, [P(title, 13.5, True, ORANGE if key else NAVY, align=PP_ALIGN.CENTER)],
           margin=0)
        tb(s, sx - 0.02, y + 1.7, sw + 0.04, 0.45, [P(body, 11.5, False, TEXT, align=PP_ALIGN.CENTER)], margin=0)
        if i < 4:
            arrow(s, sx + sw / 2 + 0.38, y + 1.05, sx + sw + gap + sw / 2 - 0.38, y + 1.05, NAVY, 2.0)
    tb(s, x + w - 2.2, y + 0.06, 2.05, 0.26, [P("↻ repeats continuously", 10.5, False, MUTED, True,
                                                 align=PP_ALIGN.RIGHT)], margin=0)

    # D1. what makes it different (visual contrast)
    y2, h2 = 3.95, 1.98
    x, w = 0.3, 4.6
    card(s, x, y2, w, h2, GREY_TINT, name="Difference")
    label(s, x + 0.15, y2 + 0.08, "WHAT MAKES IT DIFFERENT", NAVY)
    rows = [("Typical tools", MUTED, ["Prioritise traffic", "Hope it helps"]),
            ("LagLens", ORANGE, ["Find WHERE", "Fix WHAT", "Check it worked"])]
    for r, (who, col, chips) in enumerate(rows):
        ry = y2 + 0.36 + r * 0.8
        pill(s, x + 0.15, ry, 1.3, 0.28, who, col, 11)
        cy = ry + 0.34
        cw = (w - 0.3 - (len(chips) - 1) * 0.3) / len(chips)
        for j, txt in enumerate(chips):
            chx = x + 0.15 + j * (cw + 0.3)
            card(s, chx, cy, cw, 0.4, WHITE, line=col, radius=0.25, name=f"Chip {txt}")
            tb(s, chx, cy, cw, 0.4, [P(txt, 11.5, True, col if r else MUTED, align=PP_ALIGN.CENTER)],
               anchor=MSO_ANCHOR.MIDDLE, margin=0.02)
            if j < len(chips) - 1:
                arrow(s, chx + cw + 0.03, cy + 0.2, chx + cw + 0.27, cy + 0.2, col, 1.75)

    # D2. key innovations
    x, w = 5.05, 7.98
    card(s, x, y2, w, h2, ORANGE_TINT, name="Innovations")
    label(s, x + 0.18, y2 + 0.08, "KEY INNOVATIONS", ORANGE)
    inn = [("search", "Finds the source", "Broadband, Wi-Fi or one specific device"),
           ("target", "Knows priorities", "Protects the call or game you need right now"),
           ("wifi", "Internet + Wi-Fi", "Manages both traffic priority and Wi-Fi airtime"),
           ("undo", "Self-checking", "Tests each change and undoes ones that don't help"),
           ("lock", "Private", "Uses only data size and timing, never content")]
    tw, tg = (w - 0.36 - 4 * 0.12) / 5, 0.12
    for i, (ic, title, body) in enumerate(inn):
        tx = x + 0.18 + i * (tw + tg)
        card(s, tx, y2 + 0.38, tw, 1.48, WHITE, radius=0.1, name=f"Innovation {title}")
        icon_circle(s, ic, tx + tw / 2 - 0.25, y2 + 0.48, 0.5, GREEN if ic == "lock" else ORANGE)
        tb(s, tx + 0.04, y2 + 1.02, tw - 0.08, 0.28, [P(title, 12.5, True, NAVY, align=PP_ALIGN.CENTER)], margin=0)
        tb(s, tx + 0.06, y2 + 1.3, tw - 0.12, 0.55, [P(body, 10.5, False, TEXT, align=PP_ALIGN.CENTER)], margin=0)

    # E. feasibility and expected impact
    y3, h3 = 6.05, 0.98
    x, w = 0.3, 7.25
    card(s, x, y3, w, h3, TINT, name="Feasibility")
    label(s, x + 0.15, y3 + 0.07, "FEASIBILITY", BRAND)
    pill(s, x + w - 2.95, y3 + 0.06, 2.8, 0.26, "Design done · Build and tests: Round 2", NAVY, 10)
    feas = [("router", "Linux-based router software (OpenWrt + CAKE)"),
            ("brain", "AI-assisted decisions, each checked against simple rules"),
            ("flask", "Planned tests: real home, Jio + Airtel lines, repeatable lab")]
    fw = (w - 0.3) / 3
    for i, (ic, txt) in enumerate(feas):
        fx = x + 0.15 + i * fw
        icon_circle(s, ic, fx, y3 + 0.42, 0.42, BRAND)
        tb(s, fx + 0.47, y3 + 0.36, fw - 0.52, 0.56, [P(txt, 11, False, TEXT)], margin=0, anchor=MSO_ANCHOR.MIDDLE)

    x, w = 7.7, 5.33
    card(s, x, y3, w, h3, GREEN_TINT, name="Impact")
    label(s, x + 0.15, y3 + 0.07, "EXPECTED IMPACT (targets, to be measured)", GREEN)
    imp = [("video", "Smoother video calls"), ("game", "Less gaming lag"),
           ("tv", "More reliable streaming"), ("scale", "Fairer bandwidth sharing")]
    iw = (w - 0.3) / 4
    for i, (ic, txt) in enumerate(imp):
        ix = x + 0.15 + i * iw
        icon_circle(s, ic, ix, y3 + 0.42, 0.42, GREEN)
        tb(s, ix + 0.46, y3 + 0.36, iw - 0.48, 0.56, [P(txt, 11, True, TEXT)], margin=0, anchor=MSO_ANCHOR.MIDDLE)

    # footer
    members = " · ".join(f"{n} ({r})" for n, r, _ in MEMBERS)
    tb(s, 0.3, 7.1, 12.73, 0.3, [([("Team Freaks: ", 10.5, True, NAVY), (members + " · " + COLLEGE, 10.5, False, MUTED)],
                                   {"align": PP_ALIGN.CENTER})], margin=0)


def main():
    prs = Presentation(str(TEMPLATE))
    cover(prs.slides[0])
    content(prs.slides[1])
    prs.core_properties.title = "LagLens: Round 1 idea submission (TELIPORT S4, Case Study 3)"
    prs.core_properties.author = "Team Freaks"
    prs.save(str(OUT))
    print(OUT)


if __name__ == "__main__":
    main()
