# 07 · Round-2 plan (Detailed Submission: Unstop lists 14 Nov–13 Dec 2026, a 10-slide deck + prototype [S])

## 1. Deliverables

- 10-slide deck.
- Working prototype: testbed + LagLens daemon + dashboard + intent UI.
- Demo video (≤ 5 min).
- Repo with README (exact versions), licence table and experiment artefacts.

## 2. Week plan

| Week | Build | Exit test |
|---|---|---|
| 0 (5–13 Nov, before R2 opens) | Get the **Flint 2** (gateway) and **Archer AX23 v1/v1.20** (second AP) and flash OpenWrt; tether the Jio and Airtel phones over USB as WAN-1/WAN-2; verify `airtime_weight`/AQL; set up the cloud irtt server; run evidence spikes A/B/C (`05_evidence_plan.md`) | Both boxes pass the airtime check; gateway routes both SIM WANs; first measured EMULATED numbers |
| 1 (14–20 Nov) | Testbed (namespaces, YAML scenarios, seeds); baselines (no QoS, static CAKE + rules, cake-autorate); collector (ePPing, irtt, tc/iw stats); own Prometheus exporter | S1–S3 reproduce; baselines logged; A/A noise measured |
| 2 (21–27 Nov) | Classifier (nfstream → LightGBM → calibration/abstain; session/day splits); capacity estimator (change-point + intent-aware target) | Macro-F1 + abstain on held-out sessions; 100→20 Mbps settle time vs cake-autorate |
| 3 (28 Nov–4 Dec) | Bottleneck locator (rules vs model, fault injection); Wi-Fi actuator on the real mt76 router (airtime/AQL/11v, capability gate); policy engine + guardrails; safety manager (commit-confirmed, LKG, watchdog); intent API/UI | Wi-Fi scenarios W1/W2; rollback demos pass |
| 4 (5–11 Dec) | Full experiment matrix (scenarios × arms × ≥5 seeds); dashboard with annotations; scripted demo; limitations page; optional 2nd-WAN module; TR-181/USP mapping slide | Report with "results that don't favour us" section |
| Buffer (12–13 Dec) | Deck, video, submission | — |

## 3. Roles (Team Freaks, 2 people; a suggestion matched to your branches)

| Who | Owns |
|---|---|
| **Uma Sai Sri Masina** (CSE Cyber Security), network and safety lead | OpenWrt router (Flint 2) + AX23 AP setup, SIM-data WANs, CAKE/IFB/nft enforcers, multi-WAN policy routing, Wi-Fi actuator, safety manager (rollback, watchdog), secrets/licence hygiene |
| **Movva Chenna Kesav** (CSE AI & ML), ML and data lead | Collector features, classifier (LightGBM + calibration/abstain), capacity estimator, bottleneck locator, evaluation and statistics |
| **Shared** | Intent API/UI, dashboard, experiment reports, deck and demo video, README |

## 4. Hardware (decided 1 Nov; details in `08_hardware_plan.md`)

| Item | Status |
|---|---|
| **GL.iNet Flint 2 (GL-MT6000)**, OpenWrt mt76 gateway | **To borrow or buy if shortlisted**; Indian price to check |
| **TP-Link Archer AX23 v1/v1.20** (OpenWrt mt76, second AP) | **To borrow or buy if shortlisted**, about ₹4,399–5,499 [S]; check the revision before opening |
| Powered USB 3 hub (two tethered phones) | To buy, about ₹1–2k (estimate) |
| Jio + Airtel mobile data (SIM), phones on USB tethering (two WANs) | Owned; watch data caps |
| MacBook + UTM Linux VM (controller, ML, netns lab) | Owned |
| 3 × USB-C Ethernet adapters | Owned |
| Free-tier cloud VM (irtt server) | To set up (free) |
| ESP32-S3 Mini (IoT / slow station) | Owned |

## 5. Risks

| Risk | Mitigation |
|---|---|
| hwsim/emulation can't show Wi-Fi effects | Do Wi-Fi on the real router |
| Weak CPU on the router | Run analytics on the laptop; report CPU |
| Not enough labelled traffic | Generate our own sessions plus the CESNET datasets; corrections loop |

## 6. Limitations we'll state (O9)

- The AP controls downlink airtime only.
- Driver-dependent knobs.
- ISP routing problems aren't bufferbloat.
- Emulation fidelity limits.
- No certification or scale testing.
- Production needs vendor Wi-Fi HAL/offload integration and USP controller rollout.
