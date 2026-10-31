# Round 1 submission package: CS3 "LagLens"

**Deadline: 1 Nov 2026, 23:59 IST** (confirmed on the gradpartners portal; Round 1 opened 23 Sep 2026, 11:00 IST).
**Internal target: final upload by 1 Nov, 17:00 IST** (≥ 6 h buffer).
**Status:** content planned and locked; slide not built yet (by request).

## Package contents

| File | Purpose |
|---|---|
| `01_concept_lock.md` | Final concept, one-liners, differentiators, scope, what we won't claim |
| `02_slide_blueprint.md` | Exact layout (inches), zone-by-zone copy, fonts, the 60-second test |
| `03_architecture_diagram.md` | Hero diagram spec + Mermaid draft + callouts |
| `04_criteria_traceability.md` | Every evaluation criterion, expected output, constraint and scenario → slide zone |
| `05_evidence_plan.md` | Spikes A/B/C to get *real* numbers before the deadline, and how to use them |
| `06_judge_qa.md` | 17 likely judge questions with answers |
| `07_round2_plan.md` | 4-week Round-2 build plan, roles, hardware, risks, limitations |
| `08_hardware_plan.md` | Our existing devices assessed, what to buy (prices, links), demo topology |
| `evidence/testbed.sh` + `summarize.py` | Emulated home testbed (no QoS vs CAKE); plumbing validated |
| `../research/01`–`09`, `../research/tools/split_rtt.py` | All research, sources and the split-RTT tool |

## Timeline to submission

| When (IST) | Task | Owner |
|---|---|---|
| **Thu 30 Oct**, day | Fill team details (below); run **Spike A** (home Wi-Fi split-RTT) and **Spike B** (testbed, 5 runs per arm) on a Linux laptop | Team |
| 30 Oct, evening | Lock final numbers into `02_slide_blueprint.md` (or keep targets); decide on Spike C | Team + Claude |
| **Fri 31 Oct**, morning | **Build the slide** in the official template (native shapes); diagram from `03` | Claude (on your go) |
| 31 Oct, afternoon | 60-second test with two outsiders; fix what they miss; font/word audit | Team |
| 31 Oct, 20:00 | **v1 PDF exported**; if the portal allows re-upload, upload v1 as a hedge | Team |
| **Sat 1 Nov**, ≤ 13:00 | Polish only (no new content); final checklist | Team |
| 1 Nov, **≤ 17:00** | **Final upload**; screenshot the confirmation | Team |

## Open inputs needed from you

1. **Team name, member names, college, branch/year**, for the cover slide.
2. Do you have a **Linux laptop** (for Spikes A/B) and/or an **OpenWrt mt76 router** (Spike C)?
3. **Portal file rules:** PDF only, or PPTX allowed? Size limit? Naming? Season 3 allowed ppt/pptx/pdf under 5 MB [S]. Check the portal's FAQ.
4. Are you happy with the name **"LagLens"**? (Alternatives: "WhereLag", "QoSense".)

## Final pre-submission checklist

- [ ] Cover: "Case Study No. 3", team name, members, college; logos untouched.
- [ ] Exactly the template's 2 slides, 16:9.
- [ ] Every row of `04_criteria_traceability.md` is visible on the slide.
- [ ] Body text ≥ 10 pt, labels ≥ 9 pt, footer ≥ 8 pt; checked at 100% zoom in the PDF.
- [ ] Every number is measured (N, setup, EMULATED/real) or labelled "target"; no ₹/$ or % claims we didn't measure.
- [ ] No competitor names; no certification claims; "no payload inspected" stated.
- [ ] Versions in the footer match `research/04`.
- [ ] PDF < 5 MB, fonts embedded, opens on another machine.
- [ ] Nothing in the deck we're unwilling to give Tata Elxsi (ideas become its property per the rules [S]).
- [ ] Uploaded by 17:00 IST, 1 Nov; confirmation screenshot saved.
