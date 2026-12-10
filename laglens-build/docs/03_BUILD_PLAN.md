# 03 · Build plan: 8 turns, one after the other

Rules for every turn:
1. `git pull`.
2. Read `HANDOFF.md`.
3. Start an AI session in `laglens-build/` with `prompts/START_TURN.md`.
4. Do this turn's steps.
5. Make the **acceptance checks** pass.
6. Update `HANDOFF.md`.
7. Push and tag `turn-N-done`.

Time estimates assume **AI writes the code** (minutes to an hour per module). The slow parts are human: installs, cabling, test runs and recording.

| Turn | Who | Target slot (IST) | AI-coding time | Human/machine time |
|---|---|---|---|---|
| 1 | Uma | Wed 10 Dec 18:00–23:00 | ~0 | Ubuntu install 1–1.5 h, tools 15 min, lab baseline runs 30 min |
| 2 | Kesav | Thu 11 Dec 08:00–13:00 | ~2–3 h | review + tests |
| 3 | Uma | Thu 11 Dec 14:00–23:00 | ~3 h | lab end-to-end runs 1–2 h, debugging on the real kernel |
| 4 | Kesav | Fri 12 Dec 08:00–13:00 | ~2–3 h | ML data recording 1 h |
| 5 | Uma | Fri 12 Dec 13:00–18:00 (**code freeze 18:00**) | ~1 h fixes | real-home setup 1 h, matrix run 1.5–2 h (scripted) |
| 6 | Kesav | Fri 12 Dec 18:00–24:00 | ~1 h scripts | results, charts, deck draft 3–4 h |
| 7 | Uma | Sat 13 Dec 08:00–12:00 | — | demo recording, deck review |
| 8 | Kesav | Sat 13 Dec 12:00–18:00 | — | video edit to 3:00, final checks, **submit by 18:00** (buffer until 23:59) |

If a turn finishes early, start the next one early; turns are ordered by dependency, not by clock. If a turn runs late, cut the **stretch** items first (marked ☆).

---

## Turn 1: Uma · PC ready + first real numbers

**Goal:** the PC runs Ubuntu with every kernel feature we need, and the lab baseline has real EMULATED numbers.

**Steps**
1. `docs/01_SETUP_PC_AND_HARDWARE.md` §1 (dual boot) → §2 (tools) → §3 (checks; paste versions into HANDOFF).
2. §4: lab baseline, **5 × none + 5 × cake**. Copy the results to `results/lab-baseline/`.
3. §4: capture **real fixtures** (`fixtures/real_*.{json,txt}`).
4. ☆ Try installing cake-autorate (pinned commit, see `docs/04_TEST_PLAN.md` §2). If it takes more than 30 min, skip it and note that in HANDOFF.

**Acceptance**
- `MODULES_OK` and `CAKE_OK` printed.
- 10 `summary.json` files exist.
- The CAKE runs show lower `latency_increase_under_load_ms_p95` than none (or explain why not).
- Real fixtures are committed.

**Handoff:** versions, both baseline numbers (median of 5), fixture list, anything that failed.

---

## Turn 2: Kesav · skeleton + MONITOR / ESTIMATE / UNDERSTAND / LOCATE / EXPLAIN

**Goal:** all "brain" modules exist, are pure Python and are unit-tested against the fixtures (no root needed).

**Steps** (ask the AI to do them in this order, with tests after each)
1. Create the layout from `docs/02` §1, `laglens/contracts.py` (copy from `docs/02` §2), `config.py`, `shell.py` (with dry-run + history), `decisionlog.py`.
2. `collector.py`: the four parsers + `Collector.sample()` with an injectable shell. Test on `fixtures/` (synthetic + Uma's `real_*`).
3. `estimator.py`: RateController + CUSUM. Test with synthetic traces (`docs/02` §5.5 success conditions).
4. `classifier.py`: RuleClassifier + MLClassifier shell (loads a model if present, else rules) + corrections.
5. `locator.py`: RuleLocator (all five rules) + tests with synthetic Samples for each verdict.
6. `report.py`: Lag Report templates for every verdict × outcome.
7. `configs/lab.json` and `configs/home_pc.json` load via `config.py`.

**Acceptance**
- `python -m unittest discover -s tests` is green.
- Coverage of every success condition in `docs/02` §5.1–5.8.
- `fixtures/EXPECTED.md` values are asserted in the tests.

**Handoff:** the module list with the public functions, and anything in `docs/02` that changed.

---

## Turn 3: Uma · ADAPT / DECIDE / VERIFY / loop, running for real in the lab

**Goal:** LagLens runs end-to-end inside the lab router namespace and fixes S1 (download + call) on a real kernel.

**Steps**
1. `probe.py` (+ tests with fake outputs).
2. `enforcer.py` exactly per `docs/02` §6, with golden dry-run tests. Then **on the PC** check that the real syntax works:
   ```bash
   sudo ./lab/testbed.sh up
   sudo ip netns exec ll-rtr python3 -m laglens --config configs/lab.json --seconds 20 --no-dashboard
   sudo ip netns exec ll-rtr tc -s qdisc show; sudo ip netns exec ll-rtr nft list ruleset
   sudo ip netns exec ll-rtr python3 -m laglens --config configs/lab.json --reset   # must leave no trace
   ```
   Fix any recipe that the kernel or nft rejects, and update `docs/02` §6.
3. `policy.py` and `verify.py` (+ table-driven tests).
4. `daemon.py` + `__main__.py` (CLI flags in `docs/02` §5.13). Safe mode on exceptions and signals.
5. Lab scenarios `lab/scenarios/S1.sh … S4.sh` and `lab/run_matrix.sh` per `docs/04_TEST_PLAN.md` §3–§4. Add a `laglens` arm to `testbed.sh` (start the daemon in `ll-rtr`, run the probe + load, stop the daemon, keep `decisions.jsonl`).
6. `deploy/pc_gateway_setup.sh`, `deploy/reset.sh`, `deploy/laglens.service`.
7. A first quick comparison: **S1 and S2, 3 runs each, arms none / cake / laglens**.

**Acceptance**
- On the PC, the LagLens arm runs without errors.
- The decision log shows `verdict → action → verify → report` for S1.
- `--reset` leaves no trace.
- Safe mode triggers on Ctrl-C.
- The quick comparison numbers are in `results/` and summarised in HANDOFF (labelled EMULATED, N = 3).

**Handoff:** what works on the real kernel, recipe changes, the quick numbers, open bugs.

---

## Turn 4: Kesav · dashboard + intent API + ML + analysis scripts

**Goal:** the user-facing parts and the AI-vs-baseline evidence.

**Steps**
1. `ui/server.py` + `ui/index.html`, per `docs/02` §5.14 and §7.
   - Live charts with plain `<canvas>` (no CDN): latency, jitter, loss, throughput, queue delay per tin, Jain fairness.
   - Verdict banner, Lag Report feed, boost form with countdown, correct-class control.
   - Test with a **replay mode**: `python -m laglens.ui.server --replay fixtures/sample_decisions.jsonl` (no root).
2. `ml/record_flows.py` and `ml/train_classifier.py` (`docs/02` §8).
3. **Data:**
   - generate labelled sessions in an Ubuntu VM on the Vivobook running `lab/testbed.sh` with traffic generators per class (`docs/04` §5);
   - plus any real-app sessions Uma recorded.
   - **At least 6 sessions per class.** Split by session.
4. Train, evaluate **rules vs LightGBM** (macro-F1, per-class F1, abstain rate, CPU time per prediction) → `results/ml/report.md`.
5. `analysis/summarize_matrix.py` + `analysis/make_charts.py`: read `results/<date>/…` → `REPORT.md` tables (`docs/04` §6) + PNG charts.
6. ☆ `MLLocator` trained on the locator fault bench (if the Turn-3 logs have enough labelled faults), compared with RuleLocator.

**Acceptance**
- Dashboard works in replay; boost and correct appear in the log.
- `results/ml/report.md` has real numbers for both rules and ML.
- The analysis scripts produce `REPORT.md` from the Turn-3 quick results.

**Handoff:** how to open the dashboard, the ML result (be honest even if ML ≤ rules), how to run the analysis.

---

## Turn 5: Uma · real home + Wi-Fi + full experiment matrix (code freeze 18:00)

**Goal:** every number for the deck.

**Steps**
1. Pull Turn 4. Run the dashboard live during a lab run (screenshot it for the deck).
2. **Real home** (Topology A or B, `docs/01` §5): `deploy/pc_gateway_setup.sh`, then a short S1 (call on the Mac + download on a phone), arms none vs laglens, 3 runs × 2 min each, labelled REAL HOME. Log the mobile data used.
3. **Wi-Fi** (only if a device was borrowed, Topology C): the S4 airtime-hog test, 3 runs, none vs laglens (FULL level). Otherwise, run S4 at PARTIAL level to show locate + advice.
4. **Full lab matrix:** `lab/run_matrix.sh`, scenarios S1–S3 (+ S5 if Topology B is set up), arms none / cake / autorate (if installed) / laglens, **5 runs each**. It's scripted, so let it run.
5. Run `analysis/summarize_matrix.py` → `results/<date>/REPORT.md`.
6. **Code freeze at 18:00:** after that, only fixes to results/analysis scripts.

**Acceptance**
- `REPORT.md` with all tables filled, the CPU overhead row, and the "results that don't favour us" section.
- The real-home result is labelled.
- The demo script (`lab/demo.sh`: reset → condition → collect → report) runs start to finish.

**Handoff:** headline numbers, screenshots, what to say about limitations.

---

## Turn 6: Kesav · results, setup guide, licences, deck draft

**Steps**
1. Check `REPORT.md`, make the charts, pick 3 headline numbers (with N and label).
2. `SETUP.md` (final setup guide: prerequisites, **exact versions** from HANDOFF, commands, config, verification). This is a brief deliverable.
3. `LICENSES.md` (CAKE/iproute2 GPL-2.0, nftables GPL-2.0, LightGBM MIT, scikit-learn BSD-3, irtt GPL-2.0, flent GPL-3.0, cake-autorate GPL-3.0 if used, Python PSF; datasets used and their licences).
4. **Architecture diagram** with the brief's six layers: **device, edge, network, data, analytics, UI** (`docs/05` slide 4).
5. **Deck draft** (10 slides) per `docs/05_DECK_AND_VIDEO.md`, in `deck/`, from the TELIPORT template.
6. Fill in `docs/06_DELIVERABLES_CHECKLIST.md`.

**Acceptance:** deck v1 complete; every number traceable to `results/`; checklist has no blank rows.

---

## Turn 7: Uma · demo recording + deck review

**Steps**
1. Record the screen (OBS) following `docs/05` §2:
   - the dashboard during S1 without LagLens, then with it;
   - the Lag Report appearing;
   - the S2 line drop;
   - a boost via the UI.
   Also record a short phone clip of the setup.
2. Review the deck for accuracy (numbers, labels, limitations).

**Acceptance:** raw clips in `video/raw/` (or a shared drive link in HANDOFF; don't commit large videos).

---

## Turn 8: Kesav · video + final checks + submit

**Steps**
1. Edit to **exactly ≤ 3:00** with voice-over (script in `docs/05` §2).
2. Final pass:
   - deck numbers = REPORT numbers;
   - roll numbers: **Uma 2023000511, Chenna Kesav 2023000452**;
   - no secrets in the repo (`git grep -nE "password|token|BEGIN .*KEY"`).
3. Export the PDF, upload the PPT + video (+ repo link) on the portal **by 18:00 IST**, and screenshot the confirmation.
4. Tag `round2-submitted`.
