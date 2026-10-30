# 07 · Round-2 plan (Detailed Submission: Unstop lists 14 Nov–13 Dec 2026, a 10-slide deck + prototype [S])

## 1. Deliverables

- 10-slide deck.
- Working prototype: testbed + LagLens daemon + dashboard + intent UI.
- Demo video (≤ 5 min).
- Repo with README (exact versions), licence table and experiment artefacts.

## 2. Week plan

| Week | Build | Exit test |
|---|---|---|
| 1 (14–20 Nov) | Testbed (namespaces, YAML scenarios, seeds); baselines (no QoS, static CAKE + rules, cake-autorate); collector (ePPing, irtt, tc/iw stats); own Prometheus exporter | S1–S3 reproduce; baselines logged; A/A noise measured |
| 2 (21–27 Nov) | Classifier (nfstream → LightGBM → calibration/abstain; session/day splits); capacity estimator (change-point + intent-aware target) | Macro-F1 + abstain on held-out sessions; 100→20 Mbps settle time vs cake-autorate |
| 3 (28 Nov–4 Dec) | Bottleneck locator (rules vs model, fault injection); Wi-Fi actuator on the real mt76 router (airtime/AQL/11v, capability gate); policy engine + guardrails; safety manager (commit-confirmed, LKG, watchdog); intent API/UI | Wi-Fi scenarios W1/W2; rollback demos pass |
| 4 (5–11 Dec) | Full experiment matrix (scenarios × arms × ≥5 seeds); dashboard with annotations; scripted demo; limitations page; optional 2nd-WAN module; TR-181/USP mapping slide | Report with "results that don't favour us" section |
| Buffer (12–13 Dec) | Deck, video, submission | — |

## 3. Roles (3-person team)

| Role | Owns |
|---|---|
| **A: Network/kernel lead** | Testbed, CAKE/IFB/nft enforcers, Wi-Fi actuator, safety manager |
| **B: ML/data lead** | Collector features, classifier, estimator, locator, evaluation |
| **C: Product/UX lead** | Intent API/UI, dashboard, experiment reports, deck/video, licences, README |

(For two people, merge C into A and B.)

## 4. Hardware to arrange now

- One OpenWrt-supported **mt76** router (MT7981/MT7986 class; check the hardware revision before buying).
- A Linux laptop (dual boot is fine).
- Optional: USB-Ethernet adapter, a smart plug for IoT, a phone for the hotspot path.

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
