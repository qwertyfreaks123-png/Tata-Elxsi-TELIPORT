# CS3: solution components, from the router to the cloud (LagLens)

*29 Oct 2026. One place listing every component of the problem and of our solution: hardware, software, standards and terms. Organised by the six layers the brief's architecture deliverable (O6) asks for: **device, edge, network, data, analytics, user interface**.*

**Related docs**
- `02_cs3_innovation_playbook.md`: the concept
- `04_cs3_open_source_landscape.md`: tool details and licences
- `05_cs3_multipath_extension.md`: second internet path
- `06_cs3_band_ssid_strategy.md`: Wi-Fi bands and SSIDs

---

## 1. The big picture

```
 DEVICE LAYER                EDGE LAYER (home gateway)                      NETWORK LAYER           CLOUD/OPERATOR (optional)
 ─────────────               ─────────────────────────────────────────      ─────────────           ─────────────────────────
 Work laptop (call)  ─┐      Wi-Fi radios 2.4 / 5 GHz (hostapd, mac80211)    WAN-1: fibre/DOCSIS     USP controller (Oktopus)
 3 Smart TVs (video) ─┤ Wi-Fi│ SENSE → LOCATE → DECIDE → ACT → PROVE          ISP buffer (bloat!)     Fleet view (OpenWISP/iCX-like)
 Game console        ─┼─────►│  our daemon modules (§3)                 ───► WAN-2: 5G FWA/phone   Model & policy updates
 IoT (2.4 GHz only)  ─┤ LAN  │ Linux kernel: tc/CAKE, IFB, nftables,         (optional)
 Phone / tablet      ─┘      │ conntrack, policy routing                     Reflectors / probe
 [optional endpoint agent]   │ Local API + web UI, metrics exporter          servers, relay (VPS)
                             └─ USP agent (obuspa) ─────────────────────────────────────────────►  (production path)
```

---

## 2. Hardware

| Component | Role in the problem | Prototype (Round 2) | Production equivalent |
|---|---|---|---|
| **Home gateway / router** | Single point every packet crosses; the only place you can queue, shape and steer | A **Linux laptop/VM with network namespaces** acting as the router (emulation, labelled K8) | CPE running OpenWrt / prplOS / RDK-B |
| **Real router (strongly recommended)** | Proves it runs on real hardware with real Wi-Fi | One **dual-band Wi-Fi 6 OpenWrt router on an mt76 driver** (e.g. MT7981/Filogic-820 class such as Xiaomi AX3000T; check the hardware revision) | Operator CPE (Tata Elxsi builds RDK-B/prpl gateways) |
| **Wi-Fi radios** | The second bottleneck (airtime), invisible to WAN shaping | Router's 2.4 + 5 GHz radios; or `mac80211_hwsim` + `wmediumd` (emulated) | Wi-Fi 6/6E/7 radios; EasyMesh extenders |
| **WAN link** | The capacity that varies (100 → 20 Mbps) and where the ISP's oversized buffer causes bufferbloat | `netem`/`tbf` on an "ISP" namespace; or your real home/hostel broadband | Fibre (GPON), DOCSIS cable, DSL, 5G FWA |
| **Second WAN (optional)** | Route around a bad path | USB-tethered phone, or a second emulated "mobile" namespace | 5G FWA / LTE backup (RDK-B WAN Manager groups) |
| **Client devices** | The traffic mix in the brief | 1–2 laptops and a phone; containers or namespaces generating call, TV, game and download traffic | Real household devices |
| **Servers / reflectors** | Targets for latency probes and test traffic | irtt / netperf / iperf3 / DASH servers in a namespace or on a spare laptop | ISP- or cloud-hosted reflectors; TR-471 test servers |
| **Relay (optional)** | Needed only to bond or duplicate across two WANs | A namespace | Operator-hosted VPS (MPTCP / WireGuard) |
| **USB-Ethernet adapter (optional)** | Gives a laptop-router a second wired port | — | — |

---

## 3. Our software modules

Each module is independently testable, with defined inputs, outputs and failure behaviour (C6).

| # | Module | Inputs → outputs | Built with (open source) | Brief clauses |
|---|---|---|---|---|
| 1 | **Collector (Sense)** | Packets' *headers*, qdisc and driver counters → time series per device, flow, tin and station | ePPing (passive TCP RTT), cake-stats / `tc -s`, `iw station dump`, debugfs airtime, irtt probes, interface counters | C4 K1 O3 |
| 2 | **Flow classifier (Understand)** | First-N packet sizes, timing and direction per flow → class (call, game, video, web, bulk, IoT) + **confidence** | nfstream features → LightGBM (Treelite/emlearn for the router) + MAPIE/crepes conformal sets. Baseline: nDPI confidence / dscpclassify-style rules | C1 C7 K1 K5 E1 |
| 3 | **Correction store** | User "this is wrong" → per-flow/device override with TTL + labelled data | SQLite/JSON; cleanlab to audit labels | K5 |
| 4 | **Link-capacity estimator** (one per WAN) | RTT/OWD under load, throughput → rate estimate + confidence | Delay-based controller + change-point detection (BOCPD/river). Baseline: cake-autorate. Ground truth: OB-UDPST (TR-471) | C2 C7 E1 E4 |
| 5 | **Bottleneck locator (Locate)** | Split RTT (home vs internet), CAKE backlog, Wi-Fi retries/airtime, capacity estimate → cause (WAN-down, WAN-up, Wi-Fi station/band, in-home uploader, remote) + confidence | Gradient-boosted attribution vs threshold rules; ground truth from fault injection | C7 E1 (LagLens core) |
| 6 | **Policy engine (Decide)** | Classes + bottleneck + active intents + guardrails → **desired policy** (TR-181-shaped JSON) | Python; guardrails in a small checker (OPA on the edge tier) | O2 C5 K4 |
| 7 | **Enforcers (Act)** | Desired policy → kernel and radio state | `tc` CAKE (rate, `diffserv4` tins), IFB + `act_ctinfo`, nftables sets with **timeout** (DSCP/fwmark), `iw … airtime_weight`, hostapd `airtime_*`, 802.11v `bss_transition`, `ip rule` policy routing (multi-WAN) | C3 K2 K3 |
| 8 | **Transaction & safety manager** | Each change → validate → apply atomically → verify → confirm **or roll back**; watchdog → known-safe state | `tc -batch`, `nft -f`/`nft -c`, OpenWrt `uci apply rollback/confirm`, last-known-good file, heartbeat watchdog | K4 K10 |
| 9 | **QoE verifier (Prove)** | Before/after metrics → keep or revert, plus an explanation | Passive RTT, irtt "call" probe; in the lab, the apps' own stats (WebRTC getStats, dash.js stalls); stability-based confidence | C4 E2 K10 |
| 10 | **Intent API** | "Prioritise my laptop's call for 60 min" → lease with TTL, budget, floor | REST (prototype); ubus on OpenWrt; USP `Operate` via obuspa (production) | C5 O5 |
| 11 | **UI** | Household view (boost, "why was it laggy?") + engineer view | Small web app; optional Home Assistant button | O5 O3 |
| 12 | **Telemetry & dashboard** | Metrics → graphs: latency, jitter, loss, throughput, **queue depth**, **fairness**, airtime, CPU | Prometheus (node_exporter, tc_exporter, cake-stats) + Grafana, or our own UI | O3 E3 E5 |
| 13 | **Experiment harness** | Scenario scripts → reset, inject condition, collect, report (baseline vs ours, seeded, repeated) | Bash/Python, netns + netem (tcconfig JSON), flent, iperf3, aiortc/dash.js, Mininet-WiFi | O4 O8 K7 K8 |
| 14 | **Data store** | Time series, decision log, labelled flows | Prometheus TSDB / SQLite / CSV-JSONL | K7 O9 |
| 15 | **Delay-split tool (exists)** | Packet capture → home-side vs internet-side delay per device | `research/tools/split_rtt.py` (stdlib Python) | C4 spike |

---

## 4. Platform software we build on (not ours)

| Component | What it is | Why we need it |
|---|---|---|
| **Linux kernel** | OS of the router | Hosts every enforcement mechanism |
| **tc (traffic control)** + **qdiscs** (CAKE, fq_codel, HTB/HFSC, netem, tbf) | Kernel queueing and shaping | Brief requires "Linux traffic control or another open, inspectable mechanism" (K2) |
| **nftables + conntrack** | Firewall, packet marking, connection tracking | Mark flows by class (DSCP) and path (fwmark); timed sets for intents |
| **IFB** (Intermediate Functional Block) | Virtual device that lets you queue *incoming* (download) traffic | Most home traffic is download |
| **mac80211 + driver (mt76)** | Linux Wi-Fi stack | Airtime fairness, AQL, per-station weights |
| **hostapd** | Wi-Fi access-point daemon | SSIDs, bands, 802.11k/v, airtime policy |
| **OpenWrt 25.12.x** (or prplOS / RDK-B) | Router operating system | Packages, UCI config, ubus, LuCI, rollback-capable apply |
| **sqm-scripts / qosify / cake-autorate** | Existing OpenWrt QoS tools | Baselines to beat, and building blocks |
| **obuspa** (TR-369 agent) | Broadband Forum reference agent | Production/remote management path (stretch) |
| **Python** (+ LightGBM, nfstream, MAPIE…) | Our control-plane language | Classifier, estimator, policy engine |

---

## 5. Standards and protocols involved

| Standard / protocol | Where it appears |
|---|---|
| **IPv4 / IPv6, TCP / UDP / QUIC** | All traffic; IPv6 required "where available" (K3) |
| **DSCP** (RFC 4594 classes; RFC 8325 DSCP → Wi-Fi WMM mapping) | How a class becomes a CAKE tin and a Wi-Fi access category |
| **ECN / L4S** (RFC 9330–9332, DualPI2) | Future low-latency path; respect ECT(1); roadmap item |
| **IEEE 802.11** (WMM, 802.11k neighbour reports, 802.11v BSS transition, airtime fairness, Wi-Fi 6/7 MLO) | Wi-Fi layer actions |
| **Wi-Fi EasyMesh** (prplMesh, RDK unified-wifi-mesh), **Wi-Fi QoS Management** (SCS/MSCS) | Multi-AP homes and standards-based QoS requests |
| **BBF TR-181** (Device:2 data model: `Device.QoS.*`, `Device.WiFi.DataElements`) | Shape of our policy and telemetry; vendor `X_` extensions for CAKE and airtime |
| **BBF TR-369 (USP)** / TR-069 (CWMP) | Remote management and intent from the operator |
| **BBF TR-471 / RFC 9097 / RFC 9946** (IP-layer capacity) | Ground truth for capacity estimation |
| **IETF RPM (responsiveness)** | User-facing responsiveness score and confidence method |
| **NAT / conntrack** | Per-device fairness behind NAT; storing class marks |
| **WireGuard / MPTCP** | Only for the optional multi-WAN relay |

---

## 6. Prototype vs production boundary

The brief requires this boundary to be stated (O9, K8).

| Aspect | Prototype (what we show) | Production (what Tata Elxsi would need) |
|---|---|---|
| Router | netns emulation on a laptop **+ one real OpenWrt mt76 router** | Certified CPE (RDK-B / prplOS), vendor SDK |
| Wi-Fi | Real router radios; logic tested in hwsim/wmediumd (labelled emulation) | Vendor Wi-Fi HAL; offload-capable chipsets; EasyMesh |
| WAN | Emulated ISP link + optional real home broadband | DOCSIS/GPON/FWA, ISP-side AQM, L4S |
| Traffic | Generated + replayed + a few real apps | Real households at scale |
| Management | Local REST API and web UI | USP controller, iCX-style fleet operations, signed policy rollouts |
| ML | Trained on lab data plus public datasets, run on the router or an edge laptop | Fleet-trained, drift-monitored, OTA model updates |
| Security | No secrets in the repo (gitleaks, sops) | Secure boot, signed packages, TR-369 authentication |

---

## 7. Glossary of terms you'll use

| Term | Meaning |
|---|---|
| **Bufferbloat** | Oversized queues (often in the modem or ISP) that add hundreds of ms of delay under load |
| **QoS / QoE** | Quality of Service (network treatment) / Quality of Experience (what the user feels) |
| **qdisc** | A Linux queueing discipline attached to an interface |
| **Shaper** | Limits the send rate to just below link capacity, so the queue forms where *we* control it |
| **AQM** | Active Queue Management: drops or marks packets early to keep delay low (CoDel, COBALT, PIE) |
| **CAKE** | A qdisc combining shaper + AQM + per-flow and per-host fairness + priority tins |
| **fq_codel** | Flow-queueing + CoDel; light and fair, no shaping by itself |
| **Tin** | A CAKE priority lane (Voice / Video / Best-Effort / Bulk) with a guaranteed share |
| **DSCP** | 6-bit priority marking in the IP header |
| **conntrack** | Kernel table of connections; lets a class mark follow a flow in both directions |
| **IFB** | Virtual interface used to shape incoming (download) traffic |
| **Policy routing / fwmark** | Choosing the route (WAN-1 vs WAN-2) per flow using a packet mark |
| **Airtime** | Share of time each Wi-Fi device occupies the radio channel; the real Wi-Fi resource |
| **AQL / airtime fairness** | Linux limits on queued airtime per station / fair airtime scheduling |
| **SSID / BSS** | Wi-Fi network name / one AP-radio instance of it |
| **Band steering / 802.11k/v** | Moving a client to a better band or AP via neighbour reports and transition requests |
| **RSSI / SNR / MCS** | Signal strength / signal-to-noise / the modulation rate a link uses |
| **RTT / OWD** | Round-trip time / one-way delay |
| **Jitter** | Variation in delay; what makes calls choppy |
| **Packet loss** | Packets that never arrive |
| **Throughput / goodput** | Raw rate / useful application data rate |
| **Latency under load** | Delay while the link is busy; the key bufferbloat metric |
| **Link capacity estimation** | Working out how fast the line really is right now |
| **Reflector** | A server we ping to measure delay |
| **Split RTT** | Our method: delay = home side (Wi-Fi/LAN) + internet side (WAN/ISP), measured passively |
| **Jain's fairness index** | 1 = perfectly fair sharing; 1/n = one user takes everything |
| **Starvation** | A traffic class getting no service at all; the brief forbids it |
| **Intent / lease** | A user's temporary request (e.g. "prioritise my call 60 min") with expiry and limits |
| **Commit-confirmed / rollback / last-known-good** | Apply a change, check it, keep it only if confirmed; otherwise revert automatically |
| **Watchdog** | Independent process that restores a safe configuration if the controller dies |
| **Classifier confidence / conformal prediction** | Calibrated certainty of a label; when unsure, abstain and use the default class |
| **Deterministic baseline** | The non-AI method (rules, cake-autorate, static CAKE) that the AI must beat |
| **RRUL / flent** | Standard "real-time response under load" test / the tool that runs it |
| **netns / netem / emulation** | Linux network namespaces / impairment emulator / testing with real software on fake links (must be labelled) |
| **TR-181 / TR-369 (USP)** | Broadband Forum device data model / remote management protocol, used by operators |
| **RDK-B / OpenWrt / prplOS** | Router software platforms (operators and Tata Elxsi use these) |
| **EasyMesh** | Wi-Fi Alliance standard for multi-AP home networks |
| **L4S / ECN** | Low-latency signalling standard used by newer apps and ISPs |
| **Multi-WAN** | Using more than one internet connection (failover or class-aware steering) |
| **MLO** | Wi-Fi 7 Multi-Link Operation: one device on several bands at once |
