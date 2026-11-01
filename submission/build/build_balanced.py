#!/usr/bin/env python3
"""LagLens Round-1 one-slider, balanced version: plain-English story with a visible technical layer.

Template cover (from build_one_slider.cover) + one content slide. Needs ICON_DIR.
Output: ../Freaks_CS3_LagLens_Round1_balanced.pptx
"""
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import PP_PLACEHOLDER
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from build_deck_v2 import (BRAND, CYAN, GREEN, GREEN_TINT, GREY_TINT, MUTED, NAVY, ORANGE, ORANGE_TINT, RED,
                           RED_TINT, TEXT, TINT, WHITE, P, arrow, card, icon, icon_circle, pill, run, tb)
from build_one_slider import COLLEGE, MEMBERS, MESSAGE, cover, label

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent.parent / "problems" / "Teliport S4_Submission Template.pptx"
OUT = HERE.parent / "Freaks_CS3_LagLens_Round1_balanced.pptx"
TECH = MUTED


def content(s):
    for sh in list(s.shapes):
        if sh.is_placeholder and sh.placeholder_format.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE):
            sh.left, sh.top, sh.width, sh.height = Inches(2.75), Inches(0.08), Inches(9.45), Inches(0.5)
            tf = sh.text_frame
            tf.word_wrap, tf.vertical_anchor = True, MSO_ANCHOR.MIDDLE
            for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
                setattr(tf, side, 0)
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            run(p, "LagLens: adaptive QoS that fixes lag at its source", 26, True, NAVY)
        elif sh.is_placeholder:
            sh._element.getparent().remove(sh._element)
    tb(s, 2.75, 0.56, 9.45, 0.3, [P("Case Study 3 · Adaptive QoS Engine for Mixed Home Broadband Traffic · "
                                    "Team Freaks, GITAM Visakhapatnam", 12, False, MUTED, align=PP_ALIGN.CENTER)],
       margin=0, anchor=MSO_ANCHOR.MIDDLE)
    card(s, 0.3, 0.93, 12.73, 0.5, NAVY, radius=0.12, name="Central message")
    tb(s, 0.45, 0.93, 12.45, 0.5, [([(MESSAGE[0], 15, True, WHITE), (MESSAGE[1], 15, True, CYAN)],
                                     {"align": PP_ALIGN.CENTER})], anchor=MSO_ANCHOR.MIDDLE)

    # ---- row 1: problem + how it works ----
    y, h = 1.53, 2.47
    x, w = 0.3, 3.55
    card(s, x, y, w, h, RED_TINT, name="Problem")
    label(s, x + 0.15, y + 0.07, "THE PROBLEM", RED)
    tb(s, x + 0.15, y + 0.28, w - 0.3, 0.32, [P("One connection, many activities", 14, True, NAVY)], margin=0)
    acts = [("video", "Video call freezes"), ("game", "Game lags"), ("tv", "Movie buffers"), ("download", "Download hogs line")]
    for i, (ic, t) in enumerate(acts):
        cx = x + 0.15 + (i % 2) * 1.68
        cy = y + 0.66 + (i // 2) * 0.42
        icon_circle(s, ic, cx, cy, 0.34, RED if i < 3 else ORANGE)
        tb(s, cx + 0.38, cy, 1.3, 0.34, [P(t, 10.5, True, TEXT)], margin=0, anchor=MSO_ANCHOR.MIDDLE)
    tb(s, x + 0.15, y + 1.55, w - 0.3, 0.9, [
        ([("Why: ", 10.5, True, RED), ("a big download fills the line's queue, so calls and games wait behind it "
                                       "(bufferbloat).", 10.5, False, TEXT)], {"after": 2}),
        ([("Often it's Wi-Fi, not the line: ", 10.5, True, RED), ("41 of 47 homes in one study hit a Wi-Fi "
                                                                  "bottleneck [1].", 10.5, False, TEXT)], {}),
    ], margin=0)

    x, w = 4.0, 9.03
    card(s, x, y, w, h, TINT, name="How it works")
    label(s, x + 0.18, y + 0.07, "OUR SOLUTION: HOW LAGLENS WORKS ON THE HOME ROUTER", BRAND)
    tb(s, x + w - 2.2, y + 0.05, 2.05, 0.26, [P("↻ repeats continuously", 10, False, MUTED, True, align=PP_ALIGN.RIGHT)],
       margin=0)
    steps = [("eye", "Monitor", "Watches delay on every device", "Passive split-RTT (home vs internet), queue + Wi-Fi stats", False),
             ("brain", "Understand", "Recognises each activity", "LightGBM on packet size and timing; abstains if unsure", False),
             ("search", "Locate the problem", "Broadband, Wi-Fi or a device?", "Line down/up · Wi-Fi station · home uploader", True),
             ("sliders", "Adapt", "Fixes it where it starts", "CAKE priority lanes · per-device Wi-Fi airtime · 2nd WAN", False),
             ("verify", "Verify", "Keeps what helps, undoes the rest", "Health check, auto-rollback, watchdog to safe default", True)]
    sw = 1.62
    gap = (w - 0.36 - 5 * sw) / 4
    for i, (ic, title, plain, tech, key) in enumerate(steps):
        sx = x + 0.18 + i * (sw + gap)
        icon_circle(s, ic, sx + sw / 2 - 0.3, y + 0.38, 0.6, ORANGE if key else BRAND)
        tb(s, sx - 0.04, y + 1.02, sw + 0.08, 0.28, [P(title, 13, True, ORANGE if key else NAVY, align=PP_ALIGN.CENTER)],
           margin=0)
        tb(s, sx - 0.04, y + 1.3, sw + 0.08, 0.42, [P(plain, 11, True, TEXT, align=PP_ALIGN.CENTER)], margin=0)
        card(s, sx, y + 1.74, sw, 0.64, WHITE, radius=0.12, name=f"Tech {title}")
        tb(s, sx + 0.04, y + 1.74, sw - 0.08, 0.64, [P(tech, 9.5, False, TECH, True, align=PP_ALIGN.CENTER)],
           margin=0.02, anchor=MSO_ANCHOR.MIDDLE)
        if i < 4:
            arrow(s, sx + sw / 2 + 0.35, y + 0.68, sx + sw + gap + sw / 2 - 0.35, y + 0.68, NAVY, 2.0)

    # ---- row 2: difference + innovations + AI vs baseline ----
    y2, h2 = 4.1, 1.95
    x, w = 0.3, 3.55
    card(s, x, y2, w, h2, GREY_TINT, name="Difference")
    label(s, x + 0.15, y2 + 0.07, "WHAT MAKES IT DIFFERENT", NAVY)
    rows = [("Typical QoS", MUTED, ["Prioritise traffic", "Hope it helps"]),
            ("LagLens", ORANGE, ["Find WHERE", "Fix WHAT", "Verify"])]
    for r, (who, col, chips) in enumerate(rows):
        ry = y2 + 0.31 + r * 0.62
        pill(s, x + 0.15, ry, 1.15, 0.23, who, col, 10)
        cy = ry + 0.27
        cw = (w - 0.3 - (len(chips) - 1) * 0.22) / len(chips)
        for j, txt in enumerate(chips):
            chx = x + 0.15 + j * (cw + 0.22)
            card(s, chx, cy, cw, 0.32, WHITE, line=col, radius=0.25, name=f"Chip {txt}")
            tb(s, chx, cy, cw, 0.32, [P(txt, 10.5, True, col if r else MUTED, align=PP_ALIGN.CENTER)],
               anchor=MSO_ANCHOR.MIDDLE, margin=0.01)
            if j < len(chips) - 1:
                arrow(s, chx + cw + 0.02, cy + 0.16, chx + cw + 0.2, cy + 0.16, col, 1.5)
    tb(s, x + 0.15, y2 + 1.58, w - 0.3, 0.36, [P("Best open QoS today (CAKE + autorate) manages the line only; "
                                                "it can't see Wi-Fi.", 9.5, False, TEXT, True)], margin=0)

    x, w = 4.0, 5.2
    card(s, x, y2, w, h2, ORANGE_TINT, name="Innovations")
    label(s, x + 0.15, y2 + 0.07, "KEY INNOVATIONS", ORANGE)
    inn = [("search", "Finds the source:", "broadband, Wi-Fi or one device"),
           ("target", "Knows priorities:", "protects the call or game you need now"),
           ("wifi", "Internet + Wi-Fi:", "manages traffic priority and Wi-Fi airtime"),
           ("undo", "Self-checking:", "tests each change, undoes ones that don't help"),
           ("lock", "Private:", "only data size and timing, no decryption")]
    for i, (ic, t, d) in enumerate(inn):
        iy = y2 + 0.33 + i * 0.315
        icon_circle(s, ic, x + 0.15, iy + 0.01, 0.27, GREEN if ic == "lock" else ORANGE, pad=0.2)
        tb(s, x + 0.5, iy, w - 0.6, 0.3, [([(t + " ", 11, True, NAVY), (d, 11, False, TEXT)], {})],
           margin=0, anchor=MSO_ANCHOR.MIDDLE)

    x, w = 9.35, 3.68
    card(s, x, y2, w, h2, TINT, name="AI vs baseline")
    label(s, x + 0.15, y2 + 0.07, "AI ONLY WHERE IT BEATS RULES", BRAND)
    rows = [("Decision", "Rule baseline", "LagLens AI"),
            ("Activity", "Port / packet-rate rules", "LightGBM + confidence"),
            ("Lag source", "Fixed thresholds", "Learned attribution"),
            ("Line speed", "cake-autorate", "Change-point + intent")]
    t = s.shapes.add_table(4, 3, Inches(x + 0.12), Inches(y2 + 0.35), Inches(w - 0.24), Inches(1.5)).table
    for i, wd in enumerate((0.82, 1.27, 1.35)):
        t.columns[i].width = Inches(wd)
    for r, row in enumerate(rows):
        t.rows[r].height = Inches(0.36)
        for c, val in enumerate(row):
            cell = t.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.04)
            cell.margin_top = cell.margin_bottom = Inches(0.01)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY if r == 0 else (WHITE if c < 2 else ORANGE_TINT)
            cell.text_frame.word_wrap = True
            col = WHITE if r == 0 else (ORANGE if c == 2 else (NAVY if c == 0 else TEXT))
            run(cell.text_frame.paragraphs[0], val, 9.5, r == 0 or c != 1, col)
    tblPr = t._tbl.tblPr
    tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")

    # ---- row 3: feasibility + expected impact ----
    y3, h3 = 6.15, 0.86
    x, w = 0.3, 6.75
    card(s, x, y3, w, h3, TINT, name="Feasibility")
    label(s, x + 0.15, y3 + 0.06, "FEASIBILITY", BRAND)
    pill(s, x + w - 2.85, y3 + 0.05, 2.7, 0.24, "Design done · Build and tests: Round 2", NAVY, 9.5)
    feas = [("router", "Linux router (CAKE, nftables) + OpenWrt mt76 Wi-Fi AP"),
            ("flask", "Tests: real home (Jio 30 + Airtel 40 Mbps) + repeatable lab"),
            ("shield", "Brief rules met: no decryption, IPv4/IPv6, rollback")]
    fw = (w - 0.3) / 3
    for i, (ic, txt) in enumerate(feas):
        fx = x + 0.15 + i * fw
        icon_circle(s, ic, fx, y3 + 0.38, 0.38, BRAND)
        tb(s, fx + 0.43, y3 + 0.32, fw - 0.48, 0.5, [P(txt, 10, False, TEXT)], margin=0, anchor=MSO_ANCHOR.MIDDLE)

    x, w = 7.2, 5.83
    card(s, x, y3, w, h3, GREEN_TINT, name="Impact")
    label(s, x + 0.15, y3 + 0.06, "EXPECTED IMPACT (targets, to be measured in Round 2)", GREEN)
    imp = [("< 30 ms", "extra delay for calls and games under heavy load"), ("< 5 s", "to adapt when line speed drops"),
           ("≥ 90%", "download speed kept: fair sharing"), ("0", "activities starved")]
    iw = (w - 0.3) / 4
    for i, (num, txt) in enumerate(imp):
        ix = x + 0.15 + i * iw
        tb(s, ix, y3 + 0.3, iw - 0.08, 0.28, [P(num, 15, True, NAVY)], margin=0)
        tb(s, ix, y3 + 0.55, iw - 0.08, 0.32, [P(txt, 8.5, False, TEXT)], margin=0)

    # ---- footer: research depth + team ----
    members = " · ".join(f"{n} ({r})" for n, r, _ in MEMBERS)
    tb(s, 0.3, 7.04, 12.73, 0.42, [
        ([("Research base: ", 9, True, NAVY),
          ("about 170 open-source tools, community reports and papers reviewed · built on CAKE, ePPing, irtt, flent, "
           "LightGBM, OpenWrt · operator-ready via TR-181 / TR-369 (RDK-B, prplOS) · "
           "[1] arXiv:2311.05499", 9, False, MUTED)], {"align": PP_ALIGN.CENTER}),
        ([("Team Freaks: ", 9, True, NAVY), (members + " · " + COLLEGE, 9, False, MUTED)], {"align": PP_ALIGN.CENTER}),
    ], margin=0)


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
