# CS1 Predictive Maintenance: where to be genuinely new

*29 Oct 2026. Companion to `01_strategy_report.md` (CS1 rubric, benchmarks, versions) and `02_cs3_innovation_playbook.md`.*

**How sources are marked**
- **[V]** means read directly (competitor repos cloned 28–29 Oct; the case PDF).
- **[S]** means a search-engine summary of the page.
- No number below is invented. Anything you haven't measured goes on the slide as a target.

---

## 1. Bottom line

1. **The model layer is already won by others.** At least one public Season-4 PoC (self-healing-fleet) reports test RMSE of 9.6 / 16.4 / 10.0 / 20.4 on FD001–4. It also has regime normalisation, a LightGBM + CNN ensemble, Mondrian conformal intervals, P1–P3 rules, MLflow, and PSI drift → champion/challenger. [V]
   - Pitching "better RUL accuracy" or "uncertainty-aware triage" puts you in a race you will lose.
2. **What nobody has built is the loop.** The brief's own words are "closed-loop", "connected fleet", "automatically raises a maintenance work order", and "today … fixed service intervals".
   - Rivals stop at *one engine → one work order*. They don't ask whether the *fleet* is better off:
     - How many failures were avoided?
     - How much engine life was thrown away by maintaining too early?
     - What happens when the workshop has only three slots a day?
   - The rivals' own gaps:
     - self-healing-fleet: "Not yet built: … live streaming replay". [V]
     - aeroguard: "Orders are simulated"; calibration is "future work". [V]
3. **Recommended concept: "FleetLoop: judge the loop, not the RMSE".**
   - A fleet replay simulator scores the whole closed loop against today's practice (run-to-failure and fixed-interval maintenance).
   - A capacity- and lead-time-aware rule agent. It stays rule-based, as the brief mandates; only its thresholds are tuned offline in the simulator.
   - A "sensor or machine?" gate that stops broken sensors from generating work orders.
4. **This is still 100% compliant:** no LLM, open-source, runs end-to-end, all four subsets.

---

## 2. What the rivals already have (don't pitch these as new)

| Capability | Where it's already public [V] |
|---|---|
| Regime normalisation (k-means, K=6) and causal rolling features | self-healing-fleet |
| LightGBM/CNN ensemble at about state-of-the-art RMSE on all four subsets | self-healing-fleet |
| Conformal RUL intervals → P1/P2/P3/human-review rules | self-healing-fleet |
| MLflow registry, PSI drift → retrain → champion/challenger | self-healing-fleet, aeroguard |
| Work-order lifecycle (open → ack → in progress → resolved), scheduler/Airflow | aeroguard |
| "HPC subsystem" work orders and a sensor-dropout handler | HarshalTheGamer (hard-coded HPC text; claims like "65–80% reduction" with no measurement) |

**Treat all of these as table stakes.** Show them in one compact box and spend your innovation budget elsewhere.

---

## 3. Idea menu, ranked

Scores are 1–5; higher is better.

| # | Idea | Novelty vs rivals | Measurable | R2 build | Use as |
|---|---|---|---|---|---|
| 1 | **Fleet replay simulator.** N engine "slots" run in parallel; each slot replays a held-out *full-life* trajectory cycle by cycle. When the agent maintains an engine, the slot is renewed with a fresh unseen engine; when an engine reaches end of life untouched, that is an **unplanned failure**. | 5 | 5 | 4 | **Headline** |
| 2 | **Capacity- and lead-time-aware rule agent.** Deadline = RUL lower bound − (parts lead time + inspection time). Schedule work orders earliest-deadline-first into *k* workshop slots per day. Escalate to a human only when no feasible slot exists or the model is uncertain. This is still plain rules. | 4 | 5 | 5 | **Headline** |
| 3 | **Cost frontier instead of ₹/$ claims.** Let *r* = cost of an unplanned failure ÷ cost of a planned visit. Sweep *r* (e.g. 2 → 50) and plot failures avoided vs life wasted for each policy. This shows judges a trade-off curve, not a made-up saving. | 4 | 5 | 5 | Proof pillar |
| 4 | **"Sensor or machine?" gate (analytical redundancy).** Predict each sensor from the others under the current regime; a residual that one sensor can't explain means a sensor fault, not engine wear. Test it by injecting stuck-at, drift, dropout and spike faults. C-MAPSS has none, but the brief asks you to handle missing values and noise. | 4 | 5 | 4 | Supporting |
| 5 | **Strong deterministic baselines.** (a) Run-to-failure. (b) Fixed-interval maintenance with the interval *optimised on training engines* (the honest version of "today"). (c) RUL point estimate + a fixed threshold. | 3 | 5 | 5 | Required for honesty |
| 6 | **Streaming fleet replay with a live dashboard** (engines start staggered, so the fleet has mixed ages). This is the substrate for #1; self-healing-fleet lists it as "not yet built". | 3 | 3 | 4 | Demo |
| 7 | **Module-level work orders.** FD003/FD004 have two fault modes (HPC and fan degradation) [S] ([C-MAPSS readme mirror](https://huggingface.co/datasets/DeveloperMindset123/CMAPSS_Jet_Engine_Simulated_Data/blob/main/readme.txt)). Cluster degradation signatures without supervision to say "inspect HPC" vs "inspect fan". The files have no per-engine fault labels, so present this as a **hypothesis with a consistency check** (FD001 is HPC-only, so it should land in one cluster). | 3 | 2 | 3 | Optional |
| 8 | Regime normalisation, conformal intervals, drift retrain | 1 | 4 | 5 | Table stakes; reuse |
| 9 | An LLM writing work orders | — | — | — | **Don't.** The brief says "No LLM required" and "keep it lightweight – no LLM". |

---

## 4. The recommended concept: FleetLoop

**One-line pitch:**
> *A model that predicts RUL well can still run a fleet badly. FleetLoop scores the whole loop (detect → predict → triage → schedule → maintain) on a replayed fleet under real workshop limits, and beats the fixed-interval practice the brief says is used today.*

### 4.1 Architecture
```
 C-MAPSS FD001–4 ─► Stream replay (staggered engines) ─► Validate & clean ─► SENSOR-OR-MACHINE GATE
                                                                        │ sensor fault → "fix sensor" ticket
                                                                        ▼
                     Regime-normalised rolling features ─► Anomaly score + RUL with interval (reuse)
                                                                        ▼
            RULE AGENT: deadline = RUL_lower − (lead time + inspection); EDF into k slots/day;
            human review only if infeasible or uncertain  →  JSON work order (module hypothesis)
                                                                        ▼
            FLEET SIMULATOR: execute order → renew slot | engine hits EOL → unplanned failure
                                                                        ▼
            LOOP METRICS + MLOps: failures, life wasted, slot use, review load; MLflow runs per policy;
            drift → retrain → champion/challenger judged on LOOP metrics, not RMSE alone
```

### 4.2 Evaluation that judges trust

**Run the loop on full lives**
- Official test trajectories are truncated (only the final true RUL is known), so the loop simulator needs **held-out training engines**, which run to failure.
- Use engine-grouped cross-validation, so no engine appears in both training and replay.
- Still report official test-set RMSE and the NASA score, for comparability with papers.

**Compare policies on the same replay**

| Policy | What it is |
|---|---|
| Run-to-failure | The brief's "caught after a breakdown" |
| Fixed interval, tuned on train | The brief's "fixed service intervals", done well |
| RUL threshold (point estimate) | What most student decks propose |
| FleetLoop | Uncertainty + deadline + capacity rules |

**Metrics per subset and per capacity *k*:**
- unplanned failures;
- mean cycles of life wasted at maintenance;
- work orders per 100 engines;
- human-review rate;
- slot utilisation;
- missed deadlines;
- the cost frontier over *r*.

**Robustness**
- Repeat with injected sensor faults. Report false work orders with and without the gate.

**Honesty rule**
- If fixed-interval maintenance wins on some subset or at some *k*, publish it, with the cause.

### 4.3 Rubric fit (Round 1 weights from the PDF)

| Criterion (weight) | FleetLoop element |
|---|---|
| Problem 15 | "Today: breakdowns or fixed intervals" → the loop metrics that matter to a fleet operator |
| Architecture 20 | The §4.1 diagram, with the simulator closing the loop |
| Data engineering 15 | Regime normalisation, causal features, the sensor-or-machine gate with a fault-injection plan |
| ML 20 | Reused state-of-the-art-class RUL with intervals, stated as such; why intervals feed deadlines |
| MLOps & agent 15 | The deadline/EDF/capacity rule table; promotion judged on loop metrics |
| Dataset coverage 10 | All four subsets; capacity sweep; module hypotheses on FD003/FD004 |
| Communication 5 | One trade-off chart (the frontier) instead of claims |

---

## 5. Round-1 evidence spike (1 day, optional but powerful)

On FD001, with 5-fold engine-grouped CV, replay held-out engines in a 20-slot fleet. Compare:
- (a) fixed-interval maintenance tuned on train;
- (b) a gradient-boosted RUL model with a point threshold;
- (c) the same model's prediction interval used as a deadline, with a capacity limit.

Put whatever comes out on the slide as "measured on FD001, N engines". The one chart that matters is **failures vs life wasted**.

---

## 6. Round-2 plan (Unstop lists 14 Nov – 13 Dec 2026 [S])

| Week | Build | Exit test |
|---|---|---|
| 1 | Data pipeline for FD001–4; reuse the RUL + interval recipe; fleet replay simulator; baselines (a)–(c) | Loop metrics reproduce from one command |
| 2 | Deadline/EDF/capacity agent; cost frontier; MLflow logs per policy and *k* | FleetLoop vs fixed interval on all four subsets |
| 3 | Sensor-or-machine gate + fault injection; streaming replay with a dashboard (Streamlit/Dash) | False work orders with and without the gate |
| 4 | Drift → retrain → challenger promoted on loop metrics; module hypotheses; report with "results that don't favour us"; demo video | Full matrix, reproducible |

---

## 7. Traps

1. Leading with RMSE, which rivals already have at about state of the art.
2. Inventing currency savings or percentage reductions. Use the cost frontier.
3. Certification claims (DO-178C, ISO 26262) for a student PoC.
4. Any LLM in the agent (it breaks the ground rules).
5. Evaluating the loop on truncated test engines (you can't observe failures there).
6. Leaking engines across folds; fitting regime clusters or scalers on test data.

---

## 8. Common pattern with CS3 (why this is one coherent strategy)

Both innovation plans make the same three moves:

| Move | CS1 FleetLoop | CS3 LagLens |
|---|---|---|
| **Locate the real cause before acting** | Sensor or machine? | Wi-Fi or WAN? Which device? |
| **Judge the closed loop, not the model** | Failures avoided vs life wasted, under workshop capacity | The apps' own QoE (freezes, rebuffering), not pings |
| **Beat the strong deterministic baseline honestly, with injected ground truth** | Optimised fixed-interval maintenance; injected sensor faults | Plain CAKE and WAN-only QoS; injected Wi-Fi/WAN faults |

**Rivals win at the model level. You win at the system level.** That system level is what both briefs actually describe ("closed-loop", "verifies whether the policy improved user experience").

---

## Sources

- **Competitor repos [V]:**
  - https://github.com/TabishShahMohsin/self-healing-fleet (results; "Known limitations / next steps")
  - https://github.com/vishal88736/aeroguard-predictive-maintenance ("Current limitations")
  - https://github.com/HarshalTheGamer/TATA_Elxsi
- **C-MAPSS subsets** (1 or 6 operating conditions; HPC, or HPC + fan fault modes) [S]:
  - https://huggingface.co/datasets/DeveloperMindset123/CMAPSS_Jet_Engine_Simulated_Data/blob/main/readme.txt
  - https://github.com/edwardzjl/CMAPSSData
  - Note: FD004 train/test counts differ between the portal text and the files (aeroguard notes this). Count from the files.
- **Case Study 1 PDF** (rubric, ground rules, "fixed service intervals") [V]: `problems/Case Study 1_ACTG_Predictive_Maintenance.pdf`
- **Benchmarks, conventions and versions:** see `01_strategy_report.md` §4.3 and the research notes it cites.
