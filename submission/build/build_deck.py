#!/usr/bin/env python3
"""Fill the official TELIPORT S4 template with the LagLens one-slider (cover + content).

Reads copy.json (slide text) and writes ../Freaks_CS3_LagLens_Round1_final.pptx (the Round-1 submission).
All visuals are native shapes so the exported PDF stays sharp.
"""
import copy
import json
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.shapes import PP_PLACEHOLDER
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent.parent / "problems" / "Teliport S4_Submission Template.pptx"
OUT = HERE.parent / "Freaks_CS3_LagLens_Round1_final.pptx"
C = json.loads((HERE / "copy.json").read_text(encoding="utf-8"))

NAVY = RGBColor(0x0B, 0x3A, 0x66)
BRAND = RGBColor(0x00, 0x8E, 0xD0)      # TELIPORT cyan-blue, slightly deepened for contrast
TINT = RGBColor(0xEC, 0xF6, 0xFC)
BOX = RGBColor(0xFF, 0xFF, 0xFF)
ORANGE = RGBColor(0xE8, 0x7A, 0x12)
RED = RGBColor(0xC0, 0x39, 0x2B)
TEXT = RGBColor(0x1F, 0x29, 0x33)
MUTED = RGBColor(0x5B, 0x67, 0x70)
LINE = RGBColor(0xB8, 0xD4, 0xE6)
AI_FILL = RGBColor(0xED, 0xEF, 0xF2)    # light grey behind the "LagLens AI" column
AI_TEXT = RGBColor(0xA8, 0x4A, 0x00)    # darker orange: 5.0:1 contrast on AI_FILL
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Calibri"


def set_run(run, text, size, bold=False, color=TEXT, italic=False):
    run.text = text
    f = run.font
    f.size, f.bold, f.italic, f.name = Pt(size), bold, italic, FONT
    f.color.rgb = color


def text_box(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, margin=0.04, name=None):
    """paras: list of (runs, opts); runs: list of (text, size, bold, color[, italic])."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(margin))
    for i, (runs, opts) in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = opts.get("align", PP_ALIGN.LEFT)
        p.space_after = Pt(opts.get("after", 0))
        p.line_spacing = opts.get("spacing", 1.0)
        for r in runs:
            set_run(p.add_run(), r[0], r[1], r[2], r[3], r[4] if len(r) > 4 else False)
    return tb


def rect(slide, x, y, w, h, fill, line=None, rounded=True, name=None, radius=0.06):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        shape.name = name
    if rounded:
        shape.adjustments[0] = radius
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(0.75)
    shape.shadow.inherit = False
    shape.text_frame.text = ""
    return shape


def badge_num(slide, x, y, n):
    o = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(0.24), Inches(0.24))
    o.fill.solid(); o.fill.fore_color.rgb = BRAND
    o.line.fill.background(); o.shadow.inherit = False
    tf = o.text_frame
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, 0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    set_run(p.add_run(), str(n), 10, True, WHITE)
    o.name = f"Badge {n}"


def section(slide, x, y, w, h, n, title, fill=TINT):
    rect(slide, x, y, w, h, fill, name=f"Card {n}")
    badge_num(slide, x + 0.08, y + 0.07, n)
    text_box(slide, x + 0.36, y + 0.04, w - 0.42, 0.3,
             [([(title, 11.5, True, NAVY)], {})], anchor=MSO_ANCHOR.MIDDLE, name=f"Header {n}")


def new_badge(slide, x, y):
    b = rect(slide, x, y, 0.38, 0.17, ORANGE, radius=0.4, name="NEW badge")
    tf = b.text_frame
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, 0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    set_run(p.add_run(), "NEW", 7.5, True, WHITE)


def flow_box(slide, x, y, w, h, key, new=False, title_size=10, body_size=8.5):
    title, body = C["boxes"][key]
    rect(slide, x, y, w, h, BOX, line=ORANGE if new else LINE, name=f"Box {title}")
    text_box(slide, x + 0.03, y + 0.02, w - 0.06, h - 0.04,
             [([(title, title_size, True, ORANGE if new else BRAND)], {"after": 1}),
              ([(body, body_size, False, TEXT)], {"spacing": 0.95})], name=f"Text {title}")
    if new:
        new_badge(slide, x + w - 0.44, y + 0.05)


def arrow(slide, x1, y1, x2, y2, color=NAVY):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(1.5)
    ln = c.line._get_or_add_ln()
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle"); tail.set("w", "med"); tail.set("len", "med")
    return c


def fill_cover(slide):
    for shape in slide.shapes:
        if not shape.has_text_frame:
            continue
        if shape.name == "Title 1" and not shape.is_placeholder:      # "Case Study No." text box
            shape.left, shape.width = Inches(3.67), Inches(6.0)
            shape.text_frame.word_wrap = False
            run = shape.text_frame.paragraphs[0].runs[0]
            run.text = C["cover_case"]
            for extra in shape.text_frame.paragraphs[0].runs[1:]:
                extra.text = ""
        elif shape.is_placeholder and shape.placeholder_format.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE):
            run = shape.text_frame.paragraphs[0].runs[0]
            run.text = C["cover_team"]
        elif shape.is_placeholder:                                     # subtitle
            shape.top = Inches(3.95); shape.height = Inches(1.45)
            shape.left = Inches(2.4); shape.width = Inches(8.55)
            tf = shape.text_frame
            tf.word_wrap = True
            sizes = [(16, True, NAVY), (13, False, TEXT), (13, False, TEXT), (13, False, TEXT)]
            for i, line in enumerate(C["cover_lines"]):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.alignment = PP_ALIGN.CENTER
                p.space_after = Pt(2)
                size, bold, color = sizes[i]
                set_run(p.add_run(), line, size, bold, color)


def fill_content(slide):
    # title placeholder -> slim band between the two logos; remove the empty body placeholder
    for shape in list(slide.shapes):
        if shape.is_placeholder and shape.placeholder_format.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE):
            shape.left, shape.top, shape.width, shape.height = Inches(2.75), Inches(0.1), Inches(9.45), Inches(0.5)
            tf = shape.text_frame
            tf.word_wrap = True
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
                setattr(tf, side, 0)
            p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
            set_run(p.add_run(), C["title"], 24, True, NAVY)
        elif shape.is_placeholder:
            shape._element.getparent().remove(shape._element)

    text_box(slide, 2.75, 0.58, 9.45, 0.28, [([(C["tagline"], 11, False, MUTED, True)], {"align": PP_ALIGN.CENTER})],
             anchor=MSO_ANCHOR.MIDDLE, name="Tagline")

    # insight bar
    rect(slide, 0.3, 0.95, 12.73, 0.52, NAVY, name="Insight bar")
    text_box(slide, 0.45, 0.97, 12.45, 0.48,
             [([("The insight  ", 11.5, True, RGBColor(0x7F, 0xD3, 0xF7)), (C["insight"], 11.5, False, WHITE)], {})],
             anchor=MSO_ANCHOR.MIDDLE, name="Insight text")

    top, bottom = 1.57, 6.85

    # (1) problem
    section(slide, 0.3, top, 3.05, 2.6, 1, "The problem")
    paras = []
    for i, t in enumerate(C["problem"]):
        color = RED if i == 3 else TEXT
        paras.append(([(t, 10, i == 3, color)], {"after": 4}))
    text_box(slide, 0.38, top + 0.36, 2.9, 2.18, paras, name="Problem text")

    # (2) constraints met
    section(slide, 0.3, top + 2.7, 3.05, bottom - top - 2.7, 2, "Brief constraints we meet")
    paras = [([("✓  ", 10, True, BRAND), (t, 9.5, False, TEXT)], {"after": 4.5}) for t in C["constraints"]]
    text_box(slide, 0.38, top + 3.06, 2.9, bottom - top - 3.1, paras, name="Constraints text")

    # (3) architecture
    ax, aw = 3.5, 6.35
    section(slide, ax, top, aw, 3.63, 3, "Architecture: " + C["arch_title"].lower())
    text_box(slide, ax + 0.1, top + 0.34, aw - 0.2, 0.22, [([(C["lanes"], 7.5, False, MUTED, True)], {})],
             name="Lanes")
    gx, gap = ax + 0.1, 0.15
    w4 = (aw - 0.2 - 3 * gap) / 4
    y1, h1 = top + 0.6, 0.95
    keys1 = [("sense", False), ("understand", False), ("locate", True), ("decide", False)]
    for i, (k, new) in enumerate(keys1):
        flow_box(slide, gx + i * (w4 + gap), y1, w4, h1, k, new)
        if i < 3:
            ex = gx + i * (w4 + gap) + w4
            arrow(slide, ex + 0.01, y1 + h1 / 2, ex + gap - 0.01, y1 + h1 / 2)
    w3 = (aw - 0.2 - 2 * gap) / 3
    y2, h2 = y1 + h1 + 0.2, 0.68
    for i, (k, new) in enumerate([("act_line", False), ("act_wifi", True), ("act_path", True)]):
        flow_box(slide, gx + i * (w3 + gap), y2, w3, h2, k, new)
    dx = gx + 3 * (w4 + gap) + w4 / 2
    arrow(slide, dx, y1 + h1 + 0.01, dx, y2 - 0.01)
    y3, h3 = y2 + h2 + 0.17, top + 3.63 - (y2 + h2 + 0.17) - 0.08
    wp = 3.45
    flow_box(slide, gx, y3, wp, h3, "prove", True)
    flow_box(slide, gx + wp + gap, y3, aw - 0.2 - wp - gap, h3, "intent", False)
    mid = gx + w3 + gap + w3 / 2
    arrow(slide, mid - 0.9, y2 + h2 + 0.01, mid - 0.9, y3 - 0.01)

    # (4) AI vs baseline
    ty = top + 3.73
    section(slide, ax, ty, aw, bottom - ty, 4, "Where AI is used, and the rule-based baseline it must beat")
    rows = C["table"]
    tbl_shape = slide.shapes.add_table(len(rows), 4, Inches(ax + 0.1), Inches(ty + 0.36), Inches(aw - 0.2),
                                       Inches(bottom - ty - 0.44))
    tbl_shape.name = "AI vs baseline table"
    tbl = tbl_shape.table
    widths = [1.05, 1.4, 2.25, 1.45]
    for i, wdt in enumerate(widths):
        tbl.columns[i].width = Inches(wdt)
    for r, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = tbl.cell(r, ci)
            cell.margin_left = cell.margin_right = Inches(0.04)
            cell.margin_top = cell.margin_bottom = Inches(0.015)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            ai = r > 0 and ci == 2
            cell.fill.fore_color.rgb = NAVY if r == 0 else (AI_FILL if ai else (BOX if r % 2 else RGBColor(0xF4, 0xF9, 0xFD)))
            p = cell.text_frame.paragraphs[0]
            cell.text_frame.word_wrap = True
            color = WHITE if r == 0 else (AI_TEXT if ai else TEXT)
            set_run(p.add_run(), val, 8, r == 0 or ci == 0 or ai, color)
    # drop the table style banding so our fills show
    tblPr = tbl._tbl.tblPr
    tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")

    # (5) evidence and targets
    rx, rw = 10.0, 3.03
    section(slide, rx, top, rw, 1.97, 5, "How we will prove it")
    paras = []
    for t in C["evidence"]:
        label, rest = t.split(":", 1)
        paras.append(([(label + ":", 9, True, NAVY), (rest, 9, False, TEXT)], {"after": 3}))
    text_box(slide, rx + 0.08, top + 0.34, rw - 0.14, 1.6, paras, name="Evidence text")

    # (6) risks
    section(slide, rx, top + 2.07, rw, 1.55, 6, "Risks and mitigations")
    paras = [([(a + " → ", 9, True, RED), (b, 9, False, TEXT)], {"after": 3}) for a, b in C["risks"]]
    text_box(slide, rx + 0.08, top + 2.41, rw - 0.14, 1.18, paras, name="Risks text")

    # (7) prototype and round 2
    section(slide, rx, top + 3.72, rw, bottom - top - 3.72, 7, "Prototype and Round 2")
    paras = []
    for t in C["poc"]:
        if ":" in t:
            label, rest = t.split(":", 1)
            paras.append(([(label + ":", 9, True, NAVY), (rest, 9, False, TEXT)], {"after": 1.5}))
        else:
            paras.append(([(t, 9, False, TEXT)], {"after": 2.5}))
    text_box(slide, rx + 0.08, top + 4.06, rw - 0.14, bottom - top - 4.1, paras, name="Prototype text")

    # footer
    text_box(slide, 0.3, 6.92, 12.73, 0.46,
             [([(C["footer1"], 8, False, MUTED)], {}), ([(C["footer2"], 8, False, MUTED)], {})],
             name="Footer")


def main():
    prs = Presentation(str(TEMPLATE))
    fill_cover(prs.slides[0])
    fill_content(prs.slides[1])
    prs.core_properties.title = "LagLens: Adaptive QoS Engine (TELIPORT S4, Case Study 3)"
    prs.core_properties.author = "Team Freaks"
    prs.save(str(OUT))
    print(OUT)


if __name__ == "__main__":
    main()
