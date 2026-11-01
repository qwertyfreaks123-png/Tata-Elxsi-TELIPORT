# 08 · Hardware plan: what we have, what to add, demo topology

*Updated 1 Nov 2026 (evening). Device serials, MACs and Wi-Fi passwords from the photos are deliberately **not** recorded here.*

## 0. Decisions (1 Nov 2026)

1. **Internet sources are Jio and Airtel mobile data (SIM), not two broadband lines.** Judges might reasonably ask why a normal home would have two fixed lines. A home with one connection plus phones on two networks is common, so the second WAN looks realistic. Mobile data also changes speed constantly. That is exactly the "line dips from 100 to 20 Mbps" case LagLens must handle (cake-autorate itself was written for variable LTE links [S]).
2. **Budget is no longer the limit.** We add the devices that make the demo cleaner, and borrow or buy them only if we are shortlisted.
3. **The main router becomes a real OpenWrt box with MediaTek mt76 Wi-Fi.** It replaces the "UTM VM router on three USB adapters" setup, which was the riskiest part of the old plan. The Archer AX23 stays as a **second AP** for roaming (802.11v) and multi-AP tests.

The Round-1 slide says: *"Jio + Airtel mobile data (SIM) as two WANs, no 2nd broadband line · OpenWrt mt76 router + 2nd AP · ESP32-S3 IoT · netns lab (EMULATED)"*.

## 1. Devices

| Device | Status | Role in LagLens | Notes |
|---|---|---|---|
| **Main router: GL.iNet Flint 2 (GL-MT6000)** | **Add** (borrow or buy if shortlisted) | Gateway: CAKE per WAN + IFB, nftables marks, per-flow WAN choice, **and** Wi-Fi airtime weights/AQL in one box | MediaTek MT7986 (Filogic 830), quad-core Cortex-A53 at 2.0 GHz, mt76 Wi-Fi 6, 2 × 2.5 GbE + 4 × 1 GbE, USB 3.0. Listed in OpenWrt's hardware database and runs stock OpenWrt [S]. About US$113–150 / €131 in recent deals [S]; **Indian price not verified**, check Amazon.in / Flipkart / GL.iNet store |
| **WAN-1: phone with Jio SIM** | Owned | USB tethering into the router | OpenWrt packages `kmod-usb-net-rndis` (most Android phones) or `kmod-usb-net-cdc-ncm` (some newer phones) [K]; check on day 1 |
| **WAN-2: phone with Airtel SIM** | Owned | Same as WAN-1 | Check the plan allows tethering and note the daily data cap; every test run logs data used |
| **Powered USB 3 hub** | **Add** (about ₹1–2k, estimate) | The Flint 2 has one USB port; the hub connects both phones and keeps them charged | |
| *Optional upgrade:* 4G/5G USB modems with the two SIMs | Only if phones are unreliable | Replace the phones as WANs | In India, Airtel-branded Huawei E3372h-607 units are sold [S]. Use them in **HiLink mode** (appears as a USB Ethernet device). Stick/NCM mode is fiddly on OpenWrt: mode-switch and DHCP problems are reported [S] |
| **Second AP: TP-Link Archer AX23 v1/v1.20 (OpenWrt, mt76)** | **Add** (about ₹4,399–5,499 [S]) | Dumb AP for 802.11v roaming and multi-AP airtime tests | **Check the label is v1.0 or v1.20 before opening**; v2 is unsupported [S]. Try OpenWrt 25.12.x; fall back to 23.05.4 if unstable [S] |
| **MacBook (M5) + UTM Linux VM** | Owned | LagLens controller, ML training, dashboard, netns testbed (EMULATED runs), local test servers | No longer the router, so no USB passthrough is needed |
| **ESP32-S3 Mini** | Owned | (a) IoT device on Home-IoT; (b) deliberately slow 802.11b station for the airtime-hog demo (`esp_wifi_set_protocol(WIFI_IF_STA, WIFI_PROTOCOL_11B)` [S]); (c) game-like UDP 60 pps source | |
| **Small cloud VM** (free tier) | Add (free) | irtt / netperf server on the internet side, so the "internet leg" is measured to a fixed point | Both SIMs are behind carrier NAT, so the server must be outside |
| 3 × USB-C → Ethernet adapters | Owned | Spare: Mac ↔ router LAN, packet capture | |
| JioFiber / Airtel ZTE boxes | Owned | **Not used in the demo.** Fallback WANs only if mobile data fails | |
| Old ADSL routers (TD-W8968, iBall, Beetel) | Owned | Retire | No usable OpenWrt/mt76 |

**Why a Flint 2 rather than only the AX23:** it runs CAKE on two WANs and drives Wi-Fi airtime in the same box, with CPU headroom for the collector, and its USB 3 port takes the phones. The AX23 (MT7621, CAKE ceiling about 120–150 Mbps reported [S]) would struggle if 5G mobile data runs above that.

**Alternatives if the Flint 2 cannot be borrowed or bought:**
- Banana Pi BPI-R3/R4 (also MediaTek Filogic, mt76, OpenWrt) [K]; more DIY work.
- The old plan: UTM VM as router and AX23 as the AP, with the phones tethered to the Mac.

## 2. Round-2 demo topology

```
Phone (Jio SIM)   ── USB tethering ─┐
                                    ├─ powered USB hub ─► GL.iNet Flint 2, OpenWrt = LagLens gateway
Phone (Airtel SIM) ─ USB tethering ─┘                     CAKE per WAN + IFB · nft marks · ip rule (per-flow WAN choice)
                                                          Wi-Fi airtime weight · per-station AQL · 802.11k/v
                                                          collector agent (split-RTT, tin + station stats)
                                     │ LAN                 │ 5 GHz "Home" / 2.4 GHz "Home-IoT"
                                     ▼                     ▼
             Archer AX23 (OpenWrt, dumb AP, mt76)    phone (WebRTC call), laptop (game + download), TV,
             second cell for 802.11v roaming          ESP32-S3 (IoT / slow 11b station)
                                     │
             MacBook + UTM VM ── LAN ─┘  controller · classifier · estimator · locator · dashboard · netns lab
                                         pushes settings to both OpenWrt boxes over SSH/ubus
Cloud VM (free tier): irtt / netperf server, the fixed "internet-side" endpoint
```

**Why the split RTT still works:** all client traffic passes through the Flint 2, so the gateway sees both legs of every flow. The "home leg" includes the Wi-Fi hop, which is what we want to isolate.

**Day-1 checks on the Flint 2:**
```bash
opkg update && opkg install kmod-sched-cake kmod-ifb kmod-usb-net-rndis kmod-usb-net-cdc-ncm
iw phy | grep -iE 'AIRTIME_FAIRNESS|AQL'                 # capability
iw dev <wlan> station set <MAC> airtime_weight 512       # must not error
iw dev <wlan> station dump | grep -i 'airtime weight'    # read back
```
On OpenWrt 25.12 the package manager is `apk`, not `opkg`; use `apk add` with the same package names. Disable flow offloading and WED, otherwise packets bypass CAKE.

**Mobile-data specifics:**
- **Data caps:** run long soak tests in the netns lab; keep real-SIM runs short and log the bytes used.
- **Varying speed is a feature:** record the estimator against measured throughput, and label real-SIM results "real home, mobile data".
- **Reproducibility:** the controlled scenarios (100→20 Mbps step, ISO + call) run in the netns lab. The real SIMs show the same behaviour on live, uncontrolled links.

## 3. Inputs resolved (1 Nov)

| Question | Answer |
|---|---|
| WAN sources for the demo | Jio and Airtel mobile data (SIM) |
| Budget | Not a constraint; extra devices borrowed or bought if shortlisted |
| Admin access to the ISP boxes | Yes (fallback only) |
| Microcontroller | ESP32-S3 Mini |
| VM | UTM (controller, not router) |
| USB-C Ethernet adapters | 3 |
