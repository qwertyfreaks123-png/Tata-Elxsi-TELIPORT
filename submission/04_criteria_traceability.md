# 04 · Traceability: every brief requirement → slide zone → evidence

Source: `problems/Case Study 3_MCV_Adaptive QoS Engine for Mixed Home Broadband Traffic.pdf`. CS3 gives no weights, so every item must be visibly answered. Zones refer to `02_slide_blueprint.md`.

## Evaluation criteria (5)

| Criterion (brief) | Slide zone | What earns it |
|---|---|---|
| Accuracy of classification and link estimation | ④ (rows 1 and 3), ⑤ | Macro-F1 + abstain %; \|estimated − true capacity\| vs cake-autorate; OB-UDPST ground truth |
| Reduction in interactive latency, jitter and packet loss | ⑤ targets, ① | p95/p99 *added* latency, jitter, loss per class; WebRTC freeze stats |
| Fairness and absence of starvation | ② chip, ③ callout 2, ⑤ | CAKE tin thresholds + per-host fairness; Jain's index; bulk ≥ 90% goodput |
| Adaptation speed and policy stability | ④ row 3, ⑤, ⑥ | Time-to-settle after 100→20 Mbps; flaps/min; refractory + rate limits |
| CPU overhead, reproducibility and clarity of results | ⑤ metrics, ⑦, footer | CPU per core at line rate; seeded scripted runs; exact versions |

## Expected outputs and acceptance evidence (9)

| Expected output | Slide zone | Round-2 artefact |
|---|---|---|
| Traffic-class and link-capacity estimator | ③ Understand + Estimate, ④ | Classifier + estimator modules with tests |
| Dynamic QoS policy engine and enforcement | ③ Decide + Act | Policy engine, CAKE/nft/airtime enforcers |
| Dashboard: latency, jitter, loss, throughput, queue depth, fairness | ③ UI, ⑦ | Grafana: 4 rows + annotations |
| Automated baseline-vs-optimised experiments | ⑤ arms | `make experiment` (testbed + flent) |
| API or UI for temporary intent | ③ Intent UI | REST `/intents` + "Boost 60 min" UI |
| Architecture: device, edge, network, data, analytics, UI | ③ lanes | `03_architecture_diagram.md` |
| Setup guide with exact versions and commands | Footer | README with pinned versions |
| Scripted demo: reset, inject, collect, report | ⑦ | `submission/evidence/testbed.sh` (seed of it) |
| Known limitations: hardware, certification, scale, proprietary | ⑥ ⑦ | Limitations page (Wi-Fi uplink, drivers, ISP routing, emulation) |

## Constraints (10)

| Constraint | Slide zone | How we meet it |
|---|---|---|
| Do not decrypt | ② chip, ③ callout 1 | Headers and timing only; DPI only as an offline lab labeller |
| Linux tc or another open mechanism | ② | CAKE, nftables, IFB, mac80211 |
| IPv4 and IPv6 | ② | CAKE, nft and ePPing are dual-stack; testbed is dual-stack where the kernel allows |
| Rollback; prevent starvation | ② ⑥ | Commit-confirmed + LKG + watchdog; tin floors |
| Classifier confidence and correction | ② ⑥ | Calibrated abstain; live user correction |
| Document third-party licences | ② chip | REUSE/scancode licence table (`research/04` §5) |
| Generated data and impairment settings for reproducibility | ② ⑤ | Seeded scenarios, impairments as files |
| Emulation labelled | ② ⑦ footer | "EMULATED" on every emulated result |
| No committed secrets | ② chip | gitleaks in CI; sops for credentials |
| Bounded, observable, reversible remediation; fail to a safe state | ③ Prove, ⑥ | TTLs, floors, rate limits, decision log, watchdog → static CAKE |

## Illustrative scenarios (3 in the brief + ours)

| Scenario | Slide | LagLens mechanism |
|---|---|---|
| ISO download during a video call | ① ⑤ | Classify call vs bulk → Video tin vs Bulk tin; ingress via IFB |
| WAN 100→20 Mbps | ① ④ ⑤ | Change-point → cut to about 0.9× achieved rate, then probe up |
| 3 TVs + gaming | ① ⑤ | Per-host fairness + game in Video tin |
| Wi-Fi airtime hog / weak link (ours) | ① ③ ⑤ | Locate Wi-Fi station → airtime/AQL → verify or revert |
