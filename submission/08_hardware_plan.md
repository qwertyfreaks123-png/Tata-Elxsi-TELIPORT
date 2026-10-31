# 08 · Hardware plan: what we have, what to buy, demo topology

*31 Oct 2026. Device serials, MACs and Wi-Fi passwords from the photos are deliberately **not** recorded here.*

## 1. What we already have (verdicts)

| Device | What it is | Can it run OpenWrt with mt76? | Use in LagLens |
|---|---|---|---|
| **JioFiber JCOW407-IN** (ISP box) | Jio ONT + router (fibre in, Ethernet + Wi-Fi out). No public spec sheet found [S] | **No** (ISP-locked) | **WAN-1.** Our router plugs into one of its LAN ports (double NAT, as designed). Turn its Wi-Fi off (or move it to a far channel) during tests, so its clients don't bypass our shaper |
| **ZTE ZXHN F670L** (Airtel GPON ONT, 2021) | ISP fibre ONT with dual-band Wi-Fi | **No** (ISP device) | **If the Airtel line is still active: a real WAN-2** for the multi-WAN demo. If not active, it's unusable |
| **TP-Link TD-W8968** (ADSL2+) | Broadcom BCM6318 on v3; Broadcom 2.4 GHz Wi-Fi | **Partial** on v3 (ADSL and Wi-Fi only partly supported; Wi-Fi about 54 Mb/s, per a forum report) [S] | Not useful for LagLens. At most a **stock-firmware "separate 2.4 GHz router" prop** to show why separate routers on the same channel don't help |
| **iBall Baton iB-WRA150N4** | ADSL2+/broadband router, 150 Mbps 1×1 2.4 GHz, stock dual-WAN | Not found in OpenWrt; treat as unsupported | Retire (optionally a "typical consumer dual-WAN" prop) |
| **Beetel 450TC1** (2012 ADSL2+ CPE) | Old ADSL router | No | Retire |
| **ESP32 mini** (please confirm: ESP32-C3 SuperMini?) | 2.4 GHz-only Wi-Fi microcontroller | n/a | **Very useful:** (a) IoT device on the IoT SSID; (b) a *deliberately slow* legacy station for the airtime-hog demo (`esp_wifi_set_protocol(WIFI_IF_STA, WIFI_PROTOCOL_11B)`; ESP-IDF API [S], verify return value), with the router's legacy rates allowed for that run; (c) a game-like UDP 60 pps traffic source |
| **MacBook (M5, 16 GB) + Linux VM** | ARM64 Linux in a VM | n/a | **Controller + testbed host** (Spike B; the full LagLens daemon in Round 2). Cannot act as the Wi-Fi AP (no Wi-Fi passthrough), which is why we need a router |

**VM check:** run `sudo modprobe sch_cake sch_netem ifb`. On Ubuntu, if a module is missing, run `sudo apt install linux-modules-extra-$(uname -r)` and retry.

## 2. What to buy (only one router is essential, and it's for Round 2, not Round 1)

| Option | Chip / Wi-Fi | Price seen | For | Against |
|---|---|---|---|---|
| **A. GL.iNet GL-MT3000 (Beryl AX)** (recommended if obtainable in time) | MediaTek **MT7981**, mt76 Wi-Fi 6; 2.5G WAN + 1G LAN; **USB 3.0**; vanilla OpenWrt supported via sysupgrade [S] ([OpenWrt ToH](https://openwrt.org/toh/gl.inet/gl-mt3000)) | US $69.99–84 on Amazon US; €71.90 at the EU store. **India price not found** (importers: [Cart2India](https://www.cart2india.com/routers/glinet-glmt3000-beryl-ax-portable-travel-router-pocketsized-wifi-6-wireless-travel-gigabit-router-with-openvpn-wireguard-for-public-hotel-wifi-use-suitable-for-cruiservairplanehotel/00000000004399476137)) [S] | The SoC family the community recommends for CAKE + airtime; USB lets a **phone tether be WAN-2**; small | Only 2 Ethernet ports; import time and cost uncertain |
| **B. TP-Link Archer AX23 v1 / v1.20 only** (cheapest local option) | MT7621 CPU + **MT7905/MT7975 (mt76) Wi-Fi 6**, 128 MB RAM, 16 MB flash [S] ([OpenWrt ToH](https://openwrt.org/toh/tp-link/archer_ax23_v1)) | About **₹4,399–5,499** on Amazon.in/Flipkart (trackers; MRP ₹10,999) [S] ([PriceBefore](https://www.pricebefore.com/tp-link-archer-ax23-ax1800-dual-band-wi-fi-6-p698842.html)) | Available locally and returnable; mt76 airtime/AQL; 4 LAN ports (one can become WAN-2 for the Airtel ONT) | **v2 uses a different SoC and is unsupported**, so check the revision on the box label before opening and return a v2. MT7621 CAKE ceiling is about 120–150 Mbps (community) [S]. ToH warns of erratic behaviour on releases after 23.05.4 [S]. Probably no USB port (unconfirmed) |
| C. Xiaomi AX3000T | MT7981, cheapest globally (about €40–61) [S] | Not listed on Amazon.in/Flipkart [S] | Great value | Import only; NAND hardware revisions complicate flashing [S] |
| D. Cudy WR3000 v1 | MT7981, OpenWrt-supported [S] | ₹13,549 on an Amazon.in tracker (Nov 2025) [S] | — | **Overpriced in India; skip** |

**Small extras (check prices yourself; not researched):**
- A USB-C → Gigabit Ethernet adapter for the Mac (wired tests, and macOS Internet Sharing for Spike A).
- 2–3 Cat6 cables.
- Optionally 1–2 more ESP32-C3 boards.

**Decision rule**
- If your **Jio plan is ≤ 150 Mbps**, or speed of purchase matters, choose **B (AX23 v1/v1.20)** and shape at ≤ 100 Mbps in the demo.
- If you want USB tethering as WAN-2 and the MT7981 class, and can get it within about a week, choose **A (GL-MT3000)**.
- **Nothing needs buying for Round 1** (deadline 1 Nov 23:59). Round 2 starts 14 Nov [S].

## 3. Round-2 demo topology

```
Jio box (JCOW407, Wi-Fi OFF) ── LAN ──► [OpenWrt mt76 router: LagLens enforcers]  ◄── WAN-2 (optional):
                                           │  CAKE (WAN+IFB) · nft marks · airtime/AQL   Airtel ONT (if active)
                                           │                                              or phone USB tether (GL-MT3000)
              ┌────────────── wired LAN ───┤──── Wi-Fi 5 GHz "Home" ── phone (WebRTC call), laptop (game/download)
   MacBook (Linux VM): controller,          └──── Wi-Fi 2.4 GHz "Home-IoT" ── ESP32 (IoT / slow 11b station), TV
   classifier, estimator, dashboard,
   irtt/netperf servers + netns testbed
```

## 4. Questions for you

1. What is your **Jio plan speed** (Mbps)? Is the **Airtel (ZTE) line still active**?
2. Can you log in to the Jio box admin page? Is a LAN port free? Can you turn its Wi-Fi off or set DMZ?
3. What hardware version is on the TD-W8968 sticker ("Ver: x.x")? (Low priority.)
4. Is your ESP32 an **ESP32-C3 SuperMini**? How many do you have?
5. Which VM app (UTM / Parallels / VMware) and which Linux distro?
6. Your budget ceiling, and do you already have a USB-C Ethernet adapter?
