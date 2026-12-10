# LagLens build kit: start here

Team Freaks (Uma Sai Sri Masina, Movva Chenna Kesav) · TELIPORT Season 4 · Case Study 3 (MCV).
**Round 2 deadline: Sat 13 Dec 2026, 23:59 IST** (portal). **Aim to submit by 18:00.**
**Deliverables:** 10-slide PPT + 3-minute video + prototype/repo.

This folder is the **whole project** for the build. Open a new AI coding session (Claude Code) **in this folder** and paste the prompt from `prompts/START_TURN.md`.

## How we work: one after the other (turns)

- We build in **turns**, not in parallel. One person works at a time, then hands over through git.
- Turns alternate by **where the hardware is**:
  - **Uma** has the PC (the LagLens gateway), the Jio router, the MacBook and the ESP32.
  - **Kesav** has the Galaxy Book, the Vivobook, the Airtel router and the neighbour's Jio.
- Code is written **by AI**, so a coding turn takes a few hours. Installs, cabling and test runs take real time, so plan around those.
- Every turn:
  1. `git pull`.
  2. Read `HANDOFF.md` (what the previous turn left).
  3. Do your turn from `docs/03_BUILD_PLAN.md`.
  4. Run the tests.
  5. **Update `HANDOFF.md`.**
  6. Commit, push, and tag `turn-N-done`.
- Everyone works on the **`main` branch**. Turns don't overlap, so there are no merge conflicts.

| Turn | Who | When (target) | What |
|---|---|---|---|
| 1 | Uma (PC) | Wed 10 Dec, evening | Ubuntu on the PC, tools, module checks, lab baseline numbers, capture real tool outputs |
| 2 | Kesav (laptop) | Thu 11 Dec, morning | Package skeleton + contracts + **sense & brain** modules (collector, estimator, classifier rules, locator, decision log, Lag Report) with tests |
| 3 | Uma (PC) | Thu 11 Dec, afternoon–evening | **Act & safety** modules (probe, enforcer, policy, verify, daemon) + lab end-to-end + scripted scenarios |
| 4 | Kesav (laptop) | Fri 12 Dec, morning | **Dashboard + intent API**, ML (flow recorder, LightGBM vs rules), analysis/report scripts |
| 5 | Uma (PC) | Fri 12 Dec, afternoon | Real-home gateway, Wi-Fi (if borrowed), **full experiment matrix**, **code freeze 18:00** |
| 6 | Kesav (laptop) | Fri 12 Dec, evening | Results tables + charts, classifier evaluation, **deck draft (10 slides)**, setup guide, licences |
| 7 | Uma (PC) | Sat 13 Dec, morning | Record the demo, review the deck |
| 8 | Kesav (laptop) | Sat 13 Dec, afternoon | Edit the **3-minute video**, final checks, **submit by 18:00** |

## Folder map

```
laglens-build/
├── README.md            ← you are here
├── CLAUDE.md            rules every AI session must follow (honesty, safety, style)
├── HANDOFF.md           status log: updated at the end of every turn
├── docs/
│   ├── 00_SOLUTION.md                 what LagLens is (the agreed solution)
│   ├── 01_SETUP_PC_AND_HARDWARE.md    Ubuntu, tools, topologies, borrowed Wi-Fi, checks
│   ├── 02_MODULES_AND_INTERFACES.md   module specs (inputs/outputs/states/failure/success), data contracts, config, log format, CLI
│   ├── 03_BUILD_PLAN.md               the 8 turns: steps, acceptance checks, AI prompts
│   ├── 04_TEST_PLAN.md                scenarios, arms, metrics formulas, run protocol, results tables
│   ├── 05_DECK_AND_VIDEO.md           10-slide outline + 3-minute video script
│   ├── 06_DELIVERABLES_CHECKLIST.md   every item the brief asks for → where it lives → status
│   └── reference/                     brief PDF, Round-1 slide, research, borrow list, Wi-Fi settings, judge Q&A
├── prompts/START_TURN.md              paste this to start any turn
├── fixtures/                          sample tool outputs (tc / iw / conntrack / ping) for tests
├── configs/                           lab.json (namespaces), home_pc.json (real home)
├── lab/                               testbed.sh (emulated home), summarize.py
├── tools/                             split_rtt.py (passive split RTT from a pcap)
└── deck/                              TELIPORT template
```

The code folders (`laglens/`, `tests/`, `ml/`, `analysis/`, `deploy/`, `results/`) are created in Turns 2–4, exactly as laid out in `docs/02_MODULES_AND_INTERFACES.md` §1.

## Non-negotiables (from the brief)

- No decryption or payload reading.
- Linux tc/CAKE enforcement.
- IPv4 + IPv6.
- Rollback + no starvation.
- Classifier confidence + correction.
- AI compared with a deterministic baseline.
- Reproducible scripts with impairment settings included.
- Emulation labelled as emulation.
- No secrets in git.
- Bounded, observable, reversible automation with a safe state.

**Never put a number on a slide that we did not measure.**
