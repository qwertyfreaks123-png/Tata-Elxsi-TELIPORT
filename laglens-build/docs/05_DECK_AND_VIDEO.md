# 05 · Deck (10 slides) and video (3 minutes)

**Template:** `deck/Teliport S4_Submission Template.pptx` (check the portal in case a Round-2 template exists).

**Style:** Calibri, navy `0B3A66` / brand blue `008ED0` / orange `E87A12` for "new". Every number has its label (EMULATED / REAL HOME) and N. Plain English first, technical line second.

**Cover:**
- Team Freaks · Case Study 3;
- Uma Sai Sri Masina (Team Lead) · 2023000511 · B.Tech CSE (Cyber Security), 4th year;
- Movva Chenna Kesav · 2023000452 · B.Tech CSE (AI & ML), 4th year;
- GITAM (Gandhi Institute of Technology and Management), Visakhapatnam.

## 1. Ten-slide outline

| # | Slide | Content | Evidence source |
|---|---|---|---|
| 1 | Title + claim | "LagLens finds where lag comes from and fixes it at the source." One-line what + team | — |
| 2 | Problem | Mixed home traffic; big queues → delay; static rules; Wi-Fi often the bottleneck (41/47 homes [1]; BLADE NSDI 2026 [2]); ~13.7 M Indian 5G-FWA homes on variable links (TRAI Oct 2026) | `reference/round2_updates_and_ideas.md` |
| 3 | Solution + what's new | The loop Monitor → Understand → Locate → Decide → Adapt → Verify → Explain; 5 differentiators | `00_SOLUTION.md` §7 |
| 4 | **Architecture (brief: device, edge, network, data, analytics, UI)** | Device (clients, ESP32) · Edge (PC gateway: collector, classifier, locator, policy, enforcer, verify) · Network (WAN-1 Jio / WAN-2 SIM, Wi-Fi AP) · Data (decision log, flows CSV, results) · Analytics (estimator, LightGBM, locator, report) · UI (dashboard + intent API) | `02` §1 |
| 5 | Modules + safety | Module table (inputs/outputs/failure/success, condensed); capability levels (works with every router); rollback, TTLs, safe mode, no starvation | `02` §5, `00` §4 |
| 6 | AI vs deterministic baseline | Table: classifier (rules vs LightGBM: macro-F1, abstain); estimator (cake-autorate vs ours: settle time, error); locator (rules: F1) | `results/ml/report.md`, `REPORT.md` |
| 7 | Prototype + testbed | Photo of the real setup + lab diagram; scenarios S1–S5; arms; protocol (N = 5, interleaved, A/A noise) | `04` |
| 8 | **Results** | S1/S2/S3 headline charts; CPU; real-home row; the "didn't win" row | `results/<date>/REPORT.md` |
| 9 | Dashboard + intent + Lag Report | Screenshot: latency/jitter/loss/throughput/queue/fairness; "Boost my call 30 min"; Lag Report feed | Turn-5 screenshots |
| 10 | Production path, limitations, roadmap | ISP pushes LagLens to RDK-B/prplOS gateways over TR-369/USP (TR-181 vendor extension, LCM container); complements experience tools (e.g. Tata Elxsi Smart Executor); limitations (downlink-only airtime, driver-dependent, no certification/scale tests, emulation fidelity); repo link | `00` §4 §8 |

References on the slides:
- [1] arXiv:2311.05499;
- [2] Guo et al., NSDI 2026 (arXiv:2603.16119);
- TRAI October 2026 subscription data;
- tool versions in `SETUP.md`.

## 2. Three-minute video script (≤ 3:00)

| Time | Visual | Voice-over (plain) |
|---|---|---|
| 0:00–0:15 | Video call freezing as a download starts (screen + audio) | "One home, one connection. A download starts, and the call freezes." |
| 0:15–0:35 | Loop graphic | "LagLens watches every device, works out what each one is doing, finds **where** the lag comes from, fixes it there, and checks it really helped." |
| 0:35–1:20 | **Live demo, S1:** dashboard without LagLens (latency spikes) → enable → banner "Located: download queue on WAN-1" → action → latency drops → Lag Report sentence appears | "Here the download filled the line's queue. LagLens put the call in the priority lane and shaped the download. Delay went from X to Y, measured." |
| 1:20–1:45 | **S2:** line drops 100 → 20 Mbps; the shaped rate follows within seconds | "When the line slows down, LagLens re-calculates shaping in under Z seconds, instead of building a huge queue." |
| 1:45–2:05 | Boost button + countdown; correct-class control | "Need your work call protected? Boost it for 30 minutes. It expires on its own, and nothing else is starved." |
| 2:05–2:30 | Results table (N = 5) + AI vs baseline + one honest limitation | "Every AI part is compared with a simple rule-based baseline…" |
| 2:30–2:50 | Production path slide | "ISPs can push LagLens to their gateways as a software update: RDK-B, prplOS, TR-369." |
| 2:50–3:00 | Team + repo | "Team Freaks, GITAM. Thank you." |

Replace X/Y/Z with **measured** numbers only.
