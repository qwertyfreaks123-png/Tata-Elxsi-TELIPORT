# CS3 Adaptive QoS: what is genuinely new, and how to win with it

*29 Oct 2026. Companion to `01_strategy_report.md`.*

**How sources are marked**
- **[V]** means I read the source directly: a competitor repo cloned on 28–29 Oct, or the Linux source.
- **[S]** means a search-engine summary of that page. Check [S] items before they go on a slide.
- No number below is invented. Anything you have not measured goes on the slide as a **target**.

---

## 1. Bottom line

1. **The obvious CS3 design is already built, and built very well, by at least two public teams.** That design is: classify flows from header timing → map them to CAKE tins → adapt the WAN rate from delay → user "boost" leases → safety shield, rollback and watchdog.
   - Pitching it as "our innovation" puts you in a tie with teams that have hundreds of paired runs, Rust runtimes, fleet consoles and real-call replays (§2).
2. **Both teams state the same gaps in their own documentation:**
   - *Wi-Fi airtime is not managed.*
   - *Generated calls don't adapt like real apps.*
   - *A physical router is the next step.*
   - *L4S is not used.*
   - That is your open lane.
3. **Recommended concept: "LagLens: fix lag where it lives".**
   - **Locate:** split every TCP flow's delay at the router into a home-side half (Wi-Fi/LAN) and an internet-side half (WAN/ISP), passively and headers-only. Add per-station Wi-Fi telemetry.
   - **Act at the right layer:** the WAN shaper when the WAN is the bottleneck; Wi-Fi airtime and queue controls when the Wi-Fi is.
   - **Prove:** use the application's own experience metrics (WebRTC freezes and jitter-buffer delay, video rebuffering), not synthetic pings.
4. **Where the AI must beat a deterministic baseline**, as the brief demands:
   - Bottleneck attribution (which layer, which device, and how confident) against threshold rules.
   - Scored on fault injection with known ground truth.
   - Plus an ablation showing that WAN-only QoS, which is the rivals' design class, cannot fix a Wi-Fi-bottlenecked home.
5. **Do this in the next 24 hours.** Run the one-day evidence spike in §6 with the tool already in this repo (`research/tools/split_rtt.py`). A single real chart from your own hostel or home Wi-Fi showing where the delay actually sat is worth more on the slide than any architecture box.
   - *Deadline reminder:* public listings disagree on the Round-1 close (24 Oct / 31 Oct / 1 Nov). See `01_strategy_report.md` §2.1.

---

## 2. What the strongest public CS3 rivals already have

| Capability | aqose (VIT Bhopal) [V] | IntentQoS [V] | Others seen [V] |
|---|---|---|---|
| Payload-free classifier | LightGBM on first 8 packets, 7 classes, calibrated; 96.9% accuracy on a sealed set (macro-F1 0.73) | Size and timing only, "no domain names" | RF/SVM on pcap features (ML-Adaptive-QoS) |
| Enforcement | CAKE tins via conntrack mark; "expected-damage" tin choice | CAKE, reshaped every 0.5 s | HTB + fq_codel |
| WAN capacity estimation | Probing, with a known over-reaction after outages | From delay under load; 100→20 Mbps recovery in 4.9 s | n/a |
| Intent | Intent API | Time-limited, budgeted "boost" lease; subscriber app in English and Hindi | Leases with expiry (ADAPTIVE_QOS_DEMO) |
| Safety | Shield, transactions, QoE verifier, watchdog (≈2 s to plain CAKE) | Safety envelope, watchdog (1.8 s) | Rollback, "fairness debt" |
| Evidence | 9 scenarios × 5 setups × 10 seeds; A/A noise runs; replayed WhatsApp calls; IPv6 | 160 seeded runs, Mann–Whitney tests; a "findings that don't favour us" section | Simulated |
| Operator angle | Prometheus exporter | Fleet console, incidents, staged model rollouts; mapping to TR-369/USP documented | n/a |

**Their own stated gaps (quoted):**
- aqose: "**No real router, no Wi-Fi, no real homes yet**". "Generated calls don't adapt their bitrate under pressure the way real apps do". "A cloud game above a quarter of the line outgrows the Voice tin". [V] [aqose README](https://github.com/shreyashsri79/aqose)
- IntentQoS: "**IntentQoS shapes the wired path; Wi-Fi airtime is not managed**". "Real codecs, real WebRTC congestion control" not used. "**L4S … is not used**". "a physical router is the next step". [V] [IntentQoS docs/JUDGES.md](https://github.com/Aryan221224/intentqos)

**What this means for you:**
- Classifier + CAKE tins + leases + watchdog is now **table stakes**. Include it as one compact box ("we reuse the established pattern").
- Spend your innovation budget on the gaps above.

---

## 3. Why the gaps are real problems, not decoration

- **Fair queueing already protects light flows.** In FQ-CoDel, a flow that empties its queue is re-added as a "new" flow and served ahead of backlogged ones. So low-rate traffic (DNS, web, many calls) is isolated without any classifier. [S] [RFC 8290 draft](https://datatracker.ietf.org/doc/draft-ietf-aqm-fq-codel/04/)
  - So on a WAN-bottlenecked link, a good CAKE baseline is hard to beat except for **heavy interactive flows**, which the rivals already target.
- **In many homes the bottleneck is the Wi-Fi, not the WAN.** WAN shaping cannot fix airtime contention.
  - The "802.11 performance anomaly" (one slow station starving everyone's airtime) and Wi-Fi bufferbloat are documented.
  - The fix (fq_codel-style queueing in mac80211 plus an airtime-fairness scheduler at the AP) reports about an order-of-magnitude latency reduction under load, and was merged into mainline Linux. [S] [Ending the Anomaly, USENIX ATC '17](https://www.usenix.org/conference/atc17/technical-sessions/presentation/hoilan-jorgesen)
  - Airtime Queue Limits (AQL) later landed in mac80211, with a per-station airtime weight (default 256). [S] [AQL patch series](https://lore.kernel.org/all/87muctcx62.fsf@toke.dk/T/)
  - The rivals say outright that they don't touch this.
- **This is the sponsor's core business.** Tata Elxsi MCV builds RDK-B/OpenWrt/prpl gateways, EasyMesh Wi-Fi, and iCX, which sells "proactive monitoring and self-healing to cut calls and truck rolls". (Citations in `01_strategy_report.md` §2.4.)
  - "Is the lag your Wi-Fi or your line?" is precisely the diagnosis that avoids a technician visit (a "truck roll").
- **The brief asks you to verify the user experience.** The rivals verify with their own traffic generators. Real apps run their own congestion control and expose their own QoE counters. WebRTC's `RTCInboundRtpStreamStats` has `freezeCount`, `totalFreezesDuration` and `jitterBufferDelay`. [S] [MDN](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats)

---

## 4. Idea menu, ranked

Scores are 1–5; higher is better.
- **Novelty:** whether rivals already do it.
- **Measurable:** whether it produces a clean before/after number.
- **R2 build:** how feasible it is in 4 weeks with laptops plus at most one cheap router.

| # | Idea | Novelty | Measurable | R2 build | Use it as |
|---|---|---|---|---|---|
| 1 | **Split-RTT bottleneck locator.** Passive TCP-timestamp RTT at the router, split into home-side vs internet-side per device. ePPing does this in eBPF on "any device which can see both directions … ex router", at >1 Mpps on one core. [S] [ePPing, PAM 2023](https://research.redhat.com/blog/publication/efficient-continuous-latency-monitoring-with-ebpf) | 5 | 5 | 5 | **Headline** |
| 2 | **Cross-layer actuation.** WAN problem → CAKE rate/tins. Wi-Fi problem → per-station airtime weight / AQL limits / per-station queue, where the driver supports it. Intent ("my call") applies at *both* layers, bounded. | 5 | 4 | 3 | **Headline** |
| 3 | **App-truth QoE harness.** Real WebRTC in headless Chromium with fake media devices, reading `getStats()` freezes and jitter-buffer delay; a real ABR player for rebuffering; real browser page loads. | 4 | 5 | 4 | **Proof pillar** |
| 4 | **Attribution model vs rule baseline.** Classify the cause: WAN-down, WAN-up, Wi-Fi airtime hog, Wi-Fi weak link, in-home uploader, remote server. Inputs are split RTT, CAKE tin backlog and drops, station signal/rate/retries/airtime, and the capacity estimate. Ground truth comes from injected faults. | 5 | 5 | 4 | **The "AI beats baseline" claim** |
| 5 | **Wi-Fi emulation that is labelled as emulation.** `mac80211_hwsim` + `wmediumd` gives a real 802.11 stack in software, with per-link SNR (and so rates and loss) set per node pair. [S] [wmediumd README](https://android.googlesource.com/platform/external/wmediumd/+show/refs/heads/android14-dev/README.md) | 4 | 4 | 3 | Testbed |
| 6 | **Real router + real homes.** An OpenWrt router on mt76 (e.g. an MT7981/Filogic-820 class device such as the Xiaomi AX3000T; check the hardware revision before buying, [S] [OpenWrt forum](https://forum.openwrt.org/t/openwrt-support-for-xiaomi-ax3000t/180490/3772)) and a 1–3 home trial with consent. Rivals list this as "next". | 4 | 4 | 3 | Credibility |
| 7 | **"Ask before you guess."** Endpoint-declared intent: a tiny opt-in agent on the user's laptop declares its own call flows to the router at confidence 1.0, and ML handles unmanaged devices (TVs, consoles). The production path is Wi-Fi CERTIFIED QoS Management (SCS, MSCS "mirroring", DSCP policy, RFC 8325 mapping). [S] [Wi-Fi Alliance](https://www.wi-fi.org/node/37398), [Wi-Fi NOW](https://wifinowglobal.com/uncategorized/wi-fi-alliance-zooms-in-on-real-time-wi-fi-qos-with-new-certification-program/) | 4 | 3 | 4 | Supporting idea |
| 8 | **L4S-ready path.** Preserve ECN, detect ECT(1) flows, and use DualPI2 where the kernel has it. DualPI2 is in mainline; the CVE range starts at 6.17 [S] ([Ubuntu CVE](https://ubuntu.com/security/CVE-2026-52997)). OpenWrt 25.12 ships kernel 6.12, so this is a production-roadmap item, not a demo. Comcast launched L4S with Apple FaceTime, NVIDIA GeForce NOW, Valve/Steam and Meta. [S] [Business Wire, Jan 2025](https://www.businesswire.com/news/home/20250129667095/en/Comcast) | 4 | 2 | 2 | Roadmap line |
| 9 | **Passive QoE in production.** TCP split-RTT; the QUIC spin bit where present (RFC 9000 §17.4 requires disabling it on ≥1 in 16 connections, so coverage is partial, [S] [Kunze et al. 2023](https://www.comsys.rwth-aachen.de/fileadmin/papers/2023/2023-kunze-spin-bit-in-the-wild.pdf)); and UDP inter-arrival jitter. | 3 | 3 | 4 | Inside idea 1 |
| 10 | Change-point WAN capacity detection (e.g. Bayesian online change-point detection) vs cake-autorate / EWMA thresholds. Targets aqose's stated "over-reacts after outage". | 3 | 5 | 4 | Optional |
| 11 | Per-person fairness (household members, not devices) | 3 | 2 | 4 | One UX line at most |
| 12 | LLM chat "intent assistant" | 1 | 1 | 5 | **Don't.** The brief warns against "merely adding a conversational interface". |

---

## 5. The recommended concept: LagLens

**One-line pitch:**
> *Most "slow internet" is not the internet. LagLens finds where the delay actually lives (Wi-Fi or line, which device, and why), fixes it at that layer within bounded limits, and proves the fix with the app's own experience metrics.*

### 5.1 Architecture (Sense → Locate → Act → Prove)
```
 DEVICES ── Wi-Fi/LAN ──► ROUTER (OpenWrt / RDK-B-portable) ──► WAN ──► ISP ──► servers
                          │
 SENSE    ePPing split-RTT (home | internet, per device)   CAKE tin stats (backlog/drops/marks)
          Wi-Fi station stats (signal, rate, retries, airtime)   capacity estimator   flow features
                          ▼
 LOCATE   Attribution model → {WAN-down, WAN-up, Wi-Fi airtime hog, weak link, in-home uploader,
          remote/server} + confidence ── rules baseline runs in shadow for comparison
                          ▼
 ACT      Policy compiler with static checks (min share > 0 per class, so no starvation by
          construction) and leased, bounded actions:
            WAN layer : CAKE bandwidth + tin marks (the established pattern, reused)
            Wi-Fi layer: per-station airtime weight / AQL / queue limits (driver permitting)
          commit-confirmed: auto-revert unless "Prove" confirms within T seconds
                          ▼
 PROVE    App-truth QoE (lab: WebRTC getStats, ABR rebuffer, page load)  |  passive QoE (field)
          → keep / revert → explanation: "Lag 21:04 was the 2.4 GHz TV's airtime, not your line"
                          ▼
 EXPOSE   Local UI + intent API; operator telemetry modelled on TR-181/USP → iCX-style "self-heal,
          avoid the truck roll"
```

### 5.2 AI vs deterministic baseline (the brief's core test)

| Question | Deterministic baseline | AI / adaptive | Metric |
|---|---|---|---|
| Where is the bottleneck? | Thresholds on RTT, retries and backlog | Gradient-boosted attribution with calibrated confidence | Macro-F1 on injected faults; time-to-correct-action; wrong-layer actions |
| Does acting at the right layer matter? | WAN-only adaptive QoS (your own system with the Wi-Fi actuator off, which is the rivals' design class) | Cross-layer | Call freezes, jitter-buffer delay and game p99 RTT in Wi-Fi-bottleneck scenarios |
| Is the WAN rate right? | Static 90–95% shaper; cake-autorate | Change-point estimator (optional) | Recovery time after 100→20 Mbps; throughput retained |

**Report it honestly.** On a purely WAN-bottlenecked link, expect plain CAKE to be close to optimal for light flows. Say so, and show your gains where they are real.
- The rivals' credibility comes from exactly this candour (IntentQoS lists results that don't favour it). [V]

### 5.3 Scenarios

**From the brief:**
- **S1:** ISO download during a call.
- **S2:** 100→20 Mbps drop.
- **S3:** three TVs plus a game.

**Wi-Fi scenarios you add** (the brief allows added scenarios if they are generic and reproducible):
- **W1, airtime hog:** a 2.4 GHz TV far from the AP on a low rate, and a work-call laptop near the AP.
- **W2, weak link:** the call laptop "walks" to a far room (SNR ramps down in wmediumd).
- **W3, burst interference:** periodic loss bursts on one link.
- **W4, mixed:** a W1 + S2 combination. The model must pick the dominant cause.

### 5.4 Prototype vs production boundary (put this on the slide)

| Item | Status |
|---|---|
| Wi-Fi in the lab | Emulated with `mac80211_hwsim` + `wmediumd`, **labelled as emulation** |
| Wi-Fi on hardware | One real mt76 router if you can get one |
| Airtime control | Downlink only. The AP cannot directly schedule client uplink airtime from Linux. |
| Kernel/driver capability | Airtime-weight effectiveness depends on the driver. **Verify in week 1 that hwsim honours it**; otherwise run the Wi-Fi actuator only on the real router. |
| Production gaps | Vendor Wi-Fi firmware, scale testing, certification, USP controller integration |

---

## 6. 24-hour evidence spike for the Round-1 slide

**Goal:** one real chart from your own network. Over time, show per-device home-side vs internet-side delay, with annotated events.

**Steps:**
1. **Router.** A Linux laptop on Ethernet (or a USB-Ethernet adapter) shares internet over its Wi-Fi as a hotspot, e.g. `nmcli dev wifi hotspot ifname wlan0 ssid TestAP password '…'`. NetworkManager's shared mode typically uses 10.42.0.0/24; check with `ip addr`.
2. **Capture on the hotspot (home-facing) interface,** so client addresses are private and both legs are visible:
   ```bash
   sudo tcpdump -i wlan0 -s 128 -w cap.pcap tcp
   ```
3. **Generate traffic and log the time of each event:**
   - A video call or a large TCP download on a phone or laptop client.
   - Walk the client to a far room.
   - Run a microwave near the AP.
   - Start a big upload from a second client.
4. **Analyse:**
   ```bash
   python3 research/tools/split_rtt.py cap.pcap --lan 10.42.0.0/24 --csv split.csv
   ```
   Plot `split.csv` in a spreadsheet: one line for home-side, one for internet-side, per device.
5. **Read it honestly:**
   - If the home side dominates during your events, that is your slide's hero chart ("in our own home, X of Y lag seconds were Wi-Fi-side").
   - If it doesn't, say so. Lead with the WAN story and keep Wi-Fi as an extension. Never extrapolate a percentage you did not measure.

**Tool notes:**
- The tool is standard-library Python. It reads classic pcap (Ethernet, Linux SLL/SLL2, raw IP; IPv4 and IPv6) and only reads headers.
- It was tested on a synthetic capture where it recovered the configured 4 ms → 90 ms home-side step for one device while keeping a second device separate.
- Limits:
  - It needs TCP timestamps. Linux, macOS and iOS clients usually send them; Windows often doesn't.
  - Delayed ACKs inflate single samples, so it reports per-second minimums.
  - UDP and QUIC flows are not covered.

---

## 7. The 1-slider for this concept (Layout A from report 01, adapted)

| Zone | Content |
|---|---|
| Title / promise | "LagLens: fix lag where it lives. Header-only, bounded, provable." |
| ① Problem | "Fair queueing protects light flows; it cannot fix a congested Wi-Fi or a heavy interactive flow" (cite RFC 8290 and Ending the Anomaly), plus your spike chart |
| ② Constraints met | Chips: no decryption · Linux tc/CAKE + mac80211 · IPv4/IPv6 · rollback · no starvation by construction · emulation labelled · licences listed |
| ③ Architecture | Sense → Locate → Act → Prove (§5.1), with the WAN box marked "established pattern" and the Wi-Fi/Locate/Prove boxes marked "new" |
| ④ AI vs baseline | The §5.2 table, with targets (not results) unless measured |
| ⑤ Evidence plan | Scenarios S1–S3 + W1–W4; seeded paired runs; A/A noise; app-truth QoE metrics; CPU overhead |
| ⑥ Boundary and risks | The §5.4 rows; risk → mitigation (attribution wrong → shadow mode + confidence gate; airtime knob unsupported → real router; TCP timestamps missing → station probes + UDP jitter) |
| ⑦ Round-2 plan | Week by week (§8) and the hardware list |
| Footer | Linux kernel/CAKE, ePPing, flent 2.3.0, iperf3 3.22, irtt 0.9.2, OpenWrt 25.12, LightGBM 4.7.0, Chromium WebRTC (versions from `01_strategy_report.md` agent checks) · "Prototype ≠ product" |

---

## 8. Round-2 build plan (Unstop lists 14 Nov – 13 Dec 2026 [S])

| Week | Build | Exit test |
|---|---|---|
| 1 | Namespace testbed + `mac80211_hwsim`/`wmediumd` AP; ePPing split-RTT; station-stats collector; CAKE + cake-autorate baselines | W1 reproduces: call jitter rises while WAN RTT stays flat. **Check whether hwsim honours airtime weights** |
| 2 | Fault-injection harness with ground-truth labels; rules baseline; attribution model with calibration; WAN actuator (reuse the standard pattern) | Attribution macro-F1 reported on held-out seeds |
| 3 | Wi-Fi actuator (bounded, leased, commit-confirmed); intent at both layers; WebRTC/ABR app-truth harness; watchdog to a safe state | W1/W2 QoE vs the WAN-only ablation, paired by seed |
| 4 | Full matrix (S1–S3, W1–W4 × baselines × seeds); dashboard (latency, jitter, loss, throughput, queue depth, Jain fairness, airtime share); one-command reproduce; real router plus 1–3 consenting homes if available; demo video | Report with a "results that don't favour us" section |

**Hardware:**
- Required: laptops (Linux or WSL2 for namespaces; `mac80211_hwsim` needs a real Linux kernel with the module).
- Strongly recommended: one OpenWrt-supported mt76 router. India price not found; check the OpenWrt hardware table for the exact revision.
- Optional: a USB-Ethernet adapter.

---

## 9. Traps specific to CS3

1. Re-pitching classifier + CAKE + leases as the innovation. It's table stakes now (§2).
2. An LLM chat interface as the headline (the brief explicitly warns against this).
3. Relying on DNS/SNI. Encrypted ClientHello and DoH erode it, and judges will ask. Keep classification header- and timing-based, and make any SNI use optional.
4. HTB/PRIO trees without guaranteed minimums (starvation). Prove "no starvation" statically, not just in tests.
5. Wi-Fi claims without labelling the emulation, or claiming uplink airtime control you don't have.
6. Promising latency or percentage gains you haven't measured. Mark them as targets.
7. Forgetting IPv6 and the reproducibility pack (versions, commands, impairment settings), which are explicit acceptance items.

---

## 10. Sources

**Competitor repos [V]**
- https://github.com/shreyashsri79/aqose (README: results and "What we haven't shown")
- https://github.com/Aryan221224/intentqos (docs/JUDGES.md)
- https://github.com/Reyna-Reddy-K/ADAPTIVE_QOS_DEMO
- https://github.com/navaneedan07/ML-Adaptive-QoS

**Queueing and Wi-Fi [S]**
- RFC 8290 / FQ-CoDel draft (sparse-flow optimisation): https://datatracker.ietf.org/doc/draft-ietf-aqm-fq-codel/04/, https://www.rfc-editor.org/rfc/rfc8290.txt
- Ending the Anomaly (USENIX ATC '17): https://www.usenix.org/conference/atc17/technical-sessions/presentation/hoilan-jorgesen, datasets: https://tohojo.hotell.kau.se/airtime-fairness/
- AQL in mac80211: https://lore.kernel.org/all/87muctcx62.fsf@toke.dk/T/
- wmediumd: https://android.googlesource.com/platform/external/wmediumd/+show/refs/heads/android14-dev/README.md
- Wi-Fi QoS Management: https://www.wi-fi.org/node/37398, https://wifinowglobal.com/uncategorized/wi-fi-alliance-zooms-in-on-real-time-wi-fi-qos-with-new-certification-program/

**Passive measurement and QoE [S]**
- ePPing: https://research.redhat.com/blog/publication/efficient-continuous-latency-monitoring-with-ebpf, https://datatracker.ietf.org/meeting/116/materials/slides-116-maprg-efficient-continuous-latency-monitoring-with-ebpf-00.pdf
- QUIC spin bit: https://www.comsys.rwth-aachen.de/fileadmin/papers/2023/2023-kunze-spin-bit-in-the-wild.pdf
- WebRTC stats: https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats

**L4S and hardware [S]**
- DualPI2 / L4S: https://ubuntu.com/security/CVE-2026-52997, https://www.businesswire.com/news/home/20250129667095/en/Comcast
- Router: https://forum.openwrt.org/t/openwrt-support-for-xiaomi-ax3000t/180490/3772
