# 02 · Slide blueprint: exact layout and copy (do not build yet)

**Template:** `problems/Teliport S4_Submission Template.pptx`, 16:9, 13.33 × 7.5 in, 2 slides (cover + content).
- **Keep:** logos, background, slide count, aspect ratio.
- **Change:** shrink the content slide's 1.45 in title placeholder to a 0.7 in band.

## Typography and style rules

| Element | Size |
|---|---|
| Title | 22–24 pt bold |
| Section headers | 12 pt bold, with a numbered badge ①–⑦ |
| Body | **≥ 10 pt** |
| Diagram labels | ≥ 9 pt |
| Footer | 8–9 pt |
| Key numbers | 16–20 pt |

- Font: the template default (sans). Two accents: **TELIPORT blue** for the system and **orange** for "NEW" items. **Red only** for problem hotspots. Grey for reused or baseline items.
- Build everything as **native shapes and text**. No screenshots, so the PDF stays crisp.
- Total word budget for the content slide: **about 260–300 words**. Cut words, never the font size.

---

## Slide 1: Cover

Fill only the template's placeholders.

| Placeholder | Content |
|---|---|
| "Case Study No." | **Case Study No. 3: Adaptive QoS Engine for Mixed Home Broadband Traffic** |
| Title ("Team Details") | **Team ‹TEAM NAME›** |
| Subtitle | ‹Member 1, Member 2, Member 3› · ‹College›, ‹Branch/Year› · Solution: **LagLens: fix lag where it lives** |

(Team fields are still open; see `README.md`.)

---

## Slide 2: Content (Layout A, "Problem → System → Proof")

```
x(in): 0.30          3.30 3.45                                   9.85 10.00          13.03
y 0.12 ┌[TELIPORT logo]   TITLE BAND (between logos, x 2.75–12.2)              [TATA logo]┐
y 0.85 ├──────────────────── INSIGHT BAR (full width, 12–13 pt bold) ──────────────────────┤
y 1.30 ├──────────────┬──────────────────────────────────────────────┬──────────────────────┤
       │① PROBLEM     │③ ARCHITECTURE (hero diagram)                 │⑤ EVIDENCE & TARGETS  │
       │              │   Sense→Understand→Locate→Decide→Act→Prove   │                      │
y 3.70 ├──────────────┤                                              ├──────────────────────┤
       │② CONSTRAINTS │                                              │⑥ RISKS → MITIGATION  │
       │   MET (chips)├──────────────────────────────────────────────┤                      │
y 5.20 │              │④ AI vs DETERMINISTIC BASELINE (table)        ├──────────────────────┤
       │              │                                              │⑦ PoC vs PRODUCTION + │
y 6.85 ├──────────────┴──────────────────────────────────────────────┴ ROUND-2 PLAN ────────┤
y 6.95 │ FOOTER: stack + versions · refs · "EMULATED unless stated · no payload inspected"  │
y 7.35 └──────────────────────────────────────────────────────────────────────────────────────┘
```

**Reading order:** title → insight → ①② → ③④ → ⑤⑥⑦. This mirrors *why → what → proof*.

### Title band (22–24 pt, 1 line) + tagline (11–12 pt)
- **LagLens: Adaptive QoS that fixes lag where it lives**
- *Payload-free · intent-aware · bounded & reversible · proven against a deterministic baseline*

### Insight bar (12–13 pt bold, about 25 words)
> Today's best open QoS (CAKE + autorate) manages only the WAN line. LagLens first **locates** the delay (line, Wi-Fi, which device, home uploader), **acts at that layer**, and **proves** it, or rolls back.

### ① Problem (about 55 words)
- One line, one Wi-Fi, many apps. An **ISO download** or a **100→20 Mbps dip** turns a work call choppy. **3 TVs + a game** fight for the same air.
- Static rules can't know what matters *now*, and opaque "smart QoS" is often switched off.
- **Wi-Fi is often the real bottleneck:** in a 47-home study, 41 homes saw a Wi-Fi bottleneck at least once [1]. Line-only QoS can't fix that.
- *(If measured, add our own number here; see `05_evidence_plan.md`, spike A.)*

### ② Constraints met (chips, 9–10 pt)
`No decryption: headers & timing only` · `Linux tc/CAKE + mac80211` · `IPv4 + IPv6` · `Rollback + no starvation (CAKE tin floors)` · `Confidence + user correction` · `Bounded, observable, reversible` · `Reproducible scripts + impairments` · `Emulation labelled` · `Licences listed · no secrets in repo`

### ③ Architecture (hero, about 40% of the slide)

The full diagram spec is in `03_architecture_diagram.md`. The layer strip it shows (O6):

DEVICES → EDGE (router) → NETWORK (WAN-1, optional WAN-2) → DATA → ANALYTICS → UI/OPERATOR

**Boxes**, each with a short label. **NEW** marks a new component (orange badge):
- **Sense:** ePPing split-RTT (home | internet) · irtt OWD/jitter · CAKE tin stats · Wi-Fi station stats
- **Understand:** header-timing classifier + confidence → abstain · live user correction
- **Locate** (NEW): WAN-down / WAN-up / Wi-Fi station X / home uploader
- **Decide:** intent + guardrails (TTL · ≤2 boosts · tin floors)
- **Act** (Wi-Fi and path are NEW):
  - Line: CAKE diffserv4 + IFB, nft marks
  - Wi-Fi: airtime weight + AQL per station · 802.11v hint
  - Path: per-flow 2nd WAN (optional)
- **Prove-or-rollback** (NEW): apply → health check → keep | revert · watchdog → static CAKE · app-truth QoE
- **Intent UI/API:** "Boost my call · 60 min" with countdown + "what changed"
- **Operator:** TR-181 Device.QoS + USP (OBUSPA); X_ extension for CAKE/airtime

### ④ AI vs deterministic baseline (table, 9–10 pt)

| Decision | Deterministic baseline | LagLens AI | Judged by |
|---|---|---|---|
| Traffic class | Port / packet-rate rules | LightGBM on first-N packet sizes & timing + calibrated abstain | Macro-F1 · abstain % · mis-prioritised bytes |
| Where's the lag? | RTT / retry thresholds | Learned attribution on split-RTT + station stats | F1 on injected faults · time-to-right-action |
| Line capacity | cake-autorate (delay AIMD) | Change-point + intent-aware delay target | Time-to-settle · overshoot · \|est − true\| |

### ⑤ Evidence & targets (about 60 words)
- **Scenarios:** ISO + call · 100→20 Mbps · 3 TVs + game · Wi-Fi airtime hog · weak Wi-Fi link · (2nd path)
- **Arms:** no QoS · static CAKE + rules · cake-autorate · LagLens. Same seed, ≥5 runs, A/A noise floor.
- **Metrics:** p95/p99 added latency, jitter, loss, Jain fairness, bulk goodput, adaptation time, flaps/min, CPU.
- **Targets** (to be measured):
  - call p95 added latency **< 30 ms** under ISO download;
  - bulk keeps **≥ 90 %** goodput;
  - **zero starvation**;
  - settle after 100→20 Mbps in **< 5 s**.
- *(Measured spike B result goes here if the laptop run completes.)*

### ⑥ Risks → mitigations (3 rows, about 45 words)
- **Wrong class** → confidence + abstain to Best-Effort; user correction applies to live flows.
- **Bad or unstable policy** → commit-confirmed on a health check; rate limits + refractory; watchdog → static CAKE.
- **Wi-Fi knob unsupported** (ath11k/Broadcom) or UDP invisible to passive RTT → capability check → DSCP/WMM fallback; irtt probes.

### ⑦ Prototype vs production + Round-2 plan (about 50 words)
- **PoC:**
  - netns testbed (EMULATED) + 1 OpenWrt 25.12 mt76 router;
  - real WebRTC/DASH clients;
  - dashboard + scripted demo (reset → inject → measure → report).
- **Production:** RDK-B/prplOS plugin, USP-managed, operator QoE telemetry → fewer truck rolls.
- **R2 weeks:**
  1. testbed + baselines
  2. classifier + estimator
  3. locator + Wi-Fi act + safety
  4. full matrix + demo

### Footer (8–9 pt, 2 lines)
- **Stack:** Linux 6.12 · OpenWrt 25.12.6 · CAKE · nftables · hostapd/mac80211 · ePPing · irtt 0.9.2 · flent 2.3.0 · iperf3 3.22 · LightGBM 4.7.0 · Prometheus/Grafana
- **Refs:** [1] arXiv:2311.05499 (Wi-Fi bottlenecks) · [2] Høiland-Jørgensen et al., USENIX ATC'17 (airtime fairness) · [3] RFC 8290/8325 · [4] cake-autorate
- **Note:** EMULATED unless stated · no payload inspected

---

## The 60-second judge test (run it with two outsiders)

| Time | The judge must already know | Carried by |
|---|---|---|
| 10 s | What it is, and why it's different (locate → act at the right layer → prove) | Title + insight bar |
| 30 s | How it works end-to-end, which constraints it meets, where the AI is | ③ diagram + ② chips + ④ table |
| 60 s | How it will be proven, what's real vs future, the Round-2 plan | ⑤ ⑥ ⑦ + footer |

## Final checks before export

- Nothing below 9 pt except the footer (≥ 8 pt).
- Every number is either measured (with N, labelled) or marked "target".
- All five evaluation criteria, nine expected outputs and ten constraints visibly answered (tick against `04_criteria_traceability.md`).
- PDF under 5 MB, fonts embedded, both slides, opens on another machine.
