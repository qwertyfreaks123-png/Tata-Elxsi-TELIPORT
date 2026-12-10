# Round 1 submission package: CS3 "LagLens" (Team Freaks)

> **Round 2 build:** everything needed to build LagLens is in [`../laglens-build/`](../laglens-build/README.md). Start there.


**Deadline: 1 Nov 2026, 23:59 IST** (confirmed on the gradpartners portal). **Upload by 17:00 IST.**

**Status (1 Nov)**
- **Final submission (team's choice): the technical one-slider**, updated with SIM-data WANs, a readable AI table and the swapped roll numbers:
  - `Freaks_CS3_LagLens_Round1_final.pptx` (editable)
  - `Freaks_CS3_LagLens_Round1_final.pdf` (to upload)
- Alternatives kept for reference: `_balanced` (plain story + technical layer) and `Freaks_CS3_LagLens_Round1.pptx/.pdf` (plain English only).
- **No measured results are included.** Every number on the slide is a clearly labelled *target*. The evidence spikes move to Round-2 week 0.
- **Hardware (if shortlisted):** Jio + Airtel mobile data (SIM) as the two WANs, a GL.iNet Flint 2 as the OpenWrt mt76 gateway, and the Archer AX23 as a second AP (see `08_hardware_plan.md`).

## Package contents

| File | Purpose |
|---|---|
| `Freaks_CS3_LagLens_Round1_final.pptx` / `.pdf` | **The Round-1 submission** (cover + one content slide), built by `build/build_deck.py` from `build/copy.json` |
| `Freaks_CS3_LagLens_Round1_balanced.pptx` / `.pdf` | Balanced alternative, built by `build/build_balanced.py` |
| `Freaks_CS3_LagLens_Round1.pptx` / `.pdf` | Plain-English alternative, built by `build/build_one_slider.py` |
| `Freaks_CS3_LagLens_Idea_Deck.pptx` | 9-slide plain-English deck for Round 2, built by `build/build_deck_v2.py` |
| `00_SOLUTION.md` | **The current solution in one place** (problem, loop, capability levels, prototype, scenarios, targets) |
| `01_concept_lock.md` | Final concept, one-liners, differentiators, scope, what we won't claim |
| `02_slide_blueprint.md` | Layout, zone-by-zone copy, fonts, the 60-second test |
| `03_architecture_diagram.md` | Hero diagram spec + Mermaid draft + callouts |
| `04_criteria_traceability.md` | Every evaluation criterion, expected output, constraint and scenario → slide zone |
| `05_evidence_plan.md` | Spikes A/B/C to get real numbers (now Round-2 week 0) |
| `06_judge_qa.md` | 17 likely judge questions with answers |
| `07_round2_plan.md` | Round-2 build plan (week 0–4), roles for 2 people, hardware status, risks, limitations |
| `08_hardware_plan.md` | Hardware decision (AX23 as OpenWrt mt76 AP), owned devices, demo topology |
| `evidence/testbed.sh` + `summarize.py` | Emulated home testbed (no QoS vs CAKE); plumbing validated |
| `../research/01`–`09`, `../research/tools/split_rtt.py` | All research, sources and the split-RTT tool |

## Upload steps (today)

1. Open `Freaks_CS3_LagLens_Round1_final.pptx` once in PowerPoint and check it looks like the PDF (fonts are Calibri).
2. Upload **`Freaks_CS3_LagLens_Round1_final.pdf`** (0.3 MB), or the PPTX if the portal asks for it (1 MB).
3. Screenshot the confirmation page.

## Final pre-submission checklist

- [x] Cover: "Case Study No. 3", Team Freaks, members with roll numbers and branch, GITAM; logos untouched; no phone numbers.
- [x] Exactly the template's 2 slides, 16:9.
- [x] Every row of `04_criteria_traceability.md` visible on the slide.
- [x] No text overflow (rendered and checked); validator passes against the template.
- [x] Every number is a labelled target; no ₹/$ or % claims we didn't measure.
- [x] No competitor names; no certification claims; "no payload is inspected" stated.
- [x] PDF < 5 MB.
- [ ] Opened in PowerPoint on your machine.
- [ ] Uploaded by 17:00 IST; confirmation screenshot saved.

## After Round 1

| When | Task |
|---|---|
| By ~5 Nov | Order the Archer AX23 v1/v1.20 |
| 5–13 Nov (week 0) | Flash and verify the AP, bring up the VM router on both WANs, run spikes A/B/C |
| 14 Nov – 13 Dec | Round-2 build (`07_round2_plan.md`) |
