# LagLens: project overview and router-suitability check

*Team Freaks · Tata Elxsi TELIPORT Season 4 · Case Study 3 (MCV): "Adaptive QoS Engine for Mixed Home Broadband Traffic" · 11 Dec 2026*

---

# Part A: the project

## A1. The problem
- **One home, one internet connection, many activities at once:** video calls, online games, three TVs streaming, a big download, phone backups, smart-home devices.
- **When one heavy activity starts, the others suffer.** A big download fills the router's waiting line (its *queue*), so a video call's packets wait behind it. The call freezes and the game lags, even though "the internet speed is fine". This is called **bufferbloat**.
- **Today's routers use fixed rules** ("games first"), or none at all. They can't tell what matters *right now*, and they never check whether a rule actually helped.
- **Often the problem isn't the internet line, it's the Wi-Fi:**
  - one study found **41 of 47 homes** had Wi-Fi bottlenecks;
  - a 2026 study (BLADE, NSDI) found the home Wi-Fi access point is the **main** delay point for real-time apps;
  - a slow or far-away device can use up the Wi-Fi's airtime and slow everyone down.
- **India specifically:** about **13.7 million homes** use 5G home internet (Jio/Airtel AirFiber, TRAI Oct 2026). Its speed changes constantly, which makes the problem worse.

## A2. What the competition asks for (the brief)
An **intent-aware QoS controller**. It must:
- recognise the kinds of traffic **without reading their content**;
- estimate the line's speed;
- manage queues and shaping with **open Linux tools**;
- **check whether the user experience actually improved**;
- let the user say "**prioritise my work call for now**" while staying fair;
- work on **IPv4 and IPv6**;
- support **rollback** and **never starve** low-priority traffic;
- show the classifier's **confidence**, and let a person **correct** it;
- compare any AI with a **simple rule-based baseline**;
- come with reproducible experiments, a dashboard, a setup guide and honest limitations.

**Example scenarios:**
- a large download during a video call;
- the line dropping from 100 to 20 Mbps;
- three TVs streaming while someone plays a game.

## A3. Our idea: LagLens
> **LagLens doesn't just prioritise internet traffic. It finds what's causing the lag and fixes it at the source.**

It runs on the **home gateway** (the box between the home devices and the internet) and repeats a loop every second:

| Step | What it does (plain words) | How (technology) |
|---|---|---|
| **Monitor** | Measures delay for every device, the line speed, the router's queues, the Wi-Fi signal and how much airtime each device uses | ping / irtt probes, Linux counters, `tc` queue stats, `iw` Wi-Fi stats, conntrack |
| **Understand** | Recognises each activity (call, game, video, download, other) from packet **size and timing only**. If unsure, it says so | Rule baseline vs **LightGBM** model, with a confidence score and "abstain"; the user can correct it |
| **Locate** *(new)* | Finds **where** the lag comes from: the line (download or upload), one device uploading, the **Wi-Fi** (which device), or outside the home | Comparing home-side vs internet-side delay, queue fill and Wi-Fi airtime |
| **Estimate** | Follows the real line speed as it changes (important for mobile/5G connections) | Delay-based shaping + change-point detection, vs the open-source cake-autorate |
| **Decide** | Picks a fix within safety limits | Time limits, max 2 boosts, a minimum share for every lane (no starvation) |
| **Adapt** | Fixes it **at the right layer** | **Line:** CAKE priority lanes + shaping. **Wi-Fi:** per-device airtime weight. **Path:** send big downloads over a second connection |
| **Verify** *(new)* | Checks after 10 s whether it helped; keeps the change or **undoes** it; falls back to a safe mode if anything goes wrong | Re-measures the same delay; rollback; safe mode |
| **Explain** *(new)* | Writes one plain sentence per decision: *"Your call lagged (+180 ms) because the laptop's download filled the Jio line. Call moved to the priority lane. Delay now +22 ms. Kept."* | "Lag Report" templates |

**Plus:**
- a simple **dashboard** (white/black/grey) showing latency, jitter, loss, speed, queue delay and fairness;
- a **"Boost my call for 30 min"** button.

**Works with every router, at different levels:**

| Level | Home has | LagLens does |
|---|---|---|
| **FULL** | Open router with suitable Wi-Fi (MediaTek mt76 + OpenWrt) | Line fix + Wi-Fi airtime fix + second path + verify |
| **PARTIAL** | Router runs LagLens but its Wi-Fi has no airtime control | Line fix + Wi-Fi priority tags + advice |
| **ADD-ON BOX** | Locked ISP router | A small box (our PC) between the ISP router and the home does the line fix + diagnosis |
| **DIAGNOSE** | No control at all | Measures, locates, explains, advises |

**Real-world path:** the ISP pushes LagLens to its own gateways (RDK-B / prplOS, the platforms Tata Elxsi works on) as a software update, managed remotely through the TR-369 standard. The customer buys nothing.

## A4. What we are building for Round 2 (prototype)
- **Software:** LagLens in Python on Linux. It is built in modules, each with tests:
  - monitor, classify, locate, estimate, decide, enforce, verify, explain;
  - dashboard + API;
  - experiment scripts;
  - ML training.
- **Lab (emulated home):** a virtual "home + ISP + server" network inside one Linux machine. Line speed and delay are set exactly, so the tests are repeatable. Results are labelled **EMULATED**.
- **Real home test:**
  - our **PC runs LagLens as the gateway**;
  - the internet comes from a phone (Jio/Airtel SIM) or the Jio fibre router;
  - real devices: a MacBook on a video call, laptops gaming/downloading, phones streaming, an **ESP32** acting as a deliberately slow Wi-Fi device.
  - Results are labelled **REAL HOME**.
- **Experiments:** each scenario runs **5 times** against **4 setups**: no QoS · static CAKE · cake-autorate · **LagLens**. We report the delay added under load, jitter, loss, speed kept, time to adapt, fairness, CPU use, and how accurate the classifier and locator are.
- **Deliverables (due Sat 13 Dec, 23:59 IST):**
  - a **10-slide PPT**;
  - a **3-minute video** (mostly live demo);
  - the **prototype/repo**.
- **Team:** **Uma** builds everything (with the Kiro AI coding tool); **Chenna Kesav** helps run devices on test day.

## A5. Where routers fit in
| Job a router can do for us | Needed for | Which routers qualify |
|---|---|---|
| **1. Wi-Fi with per-device airtime control** | The **FULL** level: the "slow device hogging Wi-Fi" fix, our strongest new feature | Only routers that pass **Tier 1** below |
| **2. Plain Wi-Fi access point** (DHCP off, so the PC is the gateway) | The **PARTIAL** level / Topology A real-home test | Almost any working Wi-Fi router (**Tier 2**) |
| **3. Internet source (WAN)** | Real-home internet into the PC | An ISP router (Jio/Airtel) or a phone |
| **4. Switch** (LAN ports to connect wired devices) | Wiring laptops/PC | Any router with LAN ports (**Tier 3**) |

---

# Part B: router-suitability check

## B1. Tiers
| Tier | Meaning | Rule |
|---|---|---|
| **Tier 1: FULL (best)** | Can do per-device Wi-Fi airtime control | **OpenWrt supports this exact model and hardware version** (openwrt.org Table of Hardware) **and** its Wi-Fi chip is **MediaTek (MT76xx / MT79xx, the "mt76" driver)**. Older **Qualcomm Atheros ath9k/ath10k** chips *may* also work: the `iw phy` test decides. GL.iNet routers with MediaTek chips (Beryl AX, Flint 2) ship with OpenWrt-based firmware already |
| **Tier 2: Plain AP (useful)** | Gives Wi-Fi with the PC as the brain (PARTIAL level) | Router works and lets you **turn off its DHCP server** (or set "Access Point mode") |
| **Tier 3: Switch / WAN only** | Wiring or internet source | Working LAN ports, or it's your ISP router |
| **Not suitable for Wi-Fi control** | — | **Broadcom** or **Realtek** Wi-Fi; **Qualcomm ath11k/ath12k** (Wi-Fi 6/7 Qualcomm); ISP-locked routers (can't install OpenWrt); old ADSL modem-routers; models whose hardware version isn't on OpenWrt's list (e.g. **TP-Link Archer AX23 v2**) |

## B2. How to check each router (5 minutes each)
1. **Read the label** on the bottom: brand, model, **hardware version** ("Ver: 1.0", "HW: V2"…), FCC ID. Take a photo.
2. **Search:** `openwrt.org/toh <brand> <model>` (or browse openwrt.org/toh). Open the model's page and note:
   - **Supported Current Rel** (should be 23.05 or newer; 25.12.2+ preferred);
   - **WLAN chips** (look for MediaTek MT76xx/MT79xx = good; Broadcom/Realtek = no);
   - the **hardware versions** listed (yours must match exactly).
3. **Decide the tier** with B1.
4. **Tier 1 only, and only with the owner's permission:** install OpenWrt (or use the GL.iNet firmware), set it as an access point, then run:
   ```bash
   iw phy | grep -iE 'AIRTIME_FAIRNESS|AQL'
   ```
   It must print both lines. If it prints nothing, the router is Tier 2 for us.

## B3. Fill this in for each router (send it to Claude to check)
| # | Brand | Model | HW version | Who owns it | WLAN chip (from OpenWrt page) | OpenWrt supported? (release) | Tier | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| 3 | | | | | | | | |

## B4. Already known
| Router | Tier | Why |
|---|---|---|
| JioFiber JCOW407-IN (Uma) | **3 (WAN) / 2 if DHCP can be turned off** | ISP-locked; usable as the internet source or a plain Wi-Fi AP |
| Airtel ZTE ZXHN F670L (Kesav) | **3 (WAN) / 2** | ISP-locked |
| TP-Link TD-W8968, iBall Baton, Beetel 450TC1 | **Not suitable** | Old ADSL modem-routers; Broadcom/unsupported |
| TP-Link Archer AX23 **v1 / v1.20** | **Tier 1** | MediaTek MT7621 + MT7905/MT7975; OpenWrt supported |
| TP-Link Archer AX23 **v2** | **Not suitable** | Qualcomm design; no OpenWrt |
| GL.iNet Beryl AX (GL-MT3000) / Flint 2 (GL-MT6000) | **Tier 1** | MediaTek, OpenWrt-based out of the box |
| Xiaomi AX3000T, Linksys E8450 / Belkin RT3200 | **Tier 1** (flashing needed) | MediaTek + OpenWrt |
| ALFA AWUS036ACM (USB adapter, not a router) | **Tier 1-like** | MediaTek MT7612U; turns the PC into the access point |
