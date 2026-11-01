# 08 · Hardware plan: what we have, what to buy, demo topology

*Updated 1 Nov 2026. Device serials, MACs and Wi-Fi passwords from the photos are deliberately **not** recorded here.*

## 0. Decision (1 Nov 2026): the OpenWrt mt76 AP is part of the solution

| Item | Decision |
|---|---|
| **What** | **TP-Link Archer AX23, hardware v1 or v1.20 only**, flashed with OpenWrt. This is the "OpenWrt mt76 AP" on the Round-1 slide |
| **Why this model** | Our lines are slow (Jio 30 + Airtel 40 = 70 Mbps), well under the MT7621's reported CAKE ceiling of about 120–150 Mbps [S]. So the cheapest locally returnable mt76 option is enough. Its mt76 Wi-Fi (MT7905/MT7975) supports per-station airtime weights and AQL [V driver / S model]. It has 4 LAN ports |
| **Price** | About **₹4,399–5,499** on Amazon.in/Flipkart (trackers; MRP ₹10,999) [S] ([PriceBefore](https://www.pricebefore.com/tp-link-archer-ax23-ax1800-dual-band-wi-fi-6-p698842.html)). Above the ₹1k target, but it is the **only paid item**; everything else is already owned or free software |
| **When** | Order by about **5 Nov**, so it's flashed and tested before Round 2 starts (14 Nov [S]) |
| **Not needed for Round 1** | Round 1 (deadline 1 Nov, 23:59 IST) is the slide only |

### Purchase and setup checklist

1. Buy from a seller with returns.
2. Before opening, check the label for **"Ver: 1.0" or "1.20"**. **v2 uses a different SoC and is not supported, so return it** [S] ([OpenWrt ToH](https://openwrt.org/toh/tp-link/archer_ax23_v1)).
3. Flash OpenWrt: try the current 25.12.x first. The ToH warns of erratic behaviour on releases after 23.05.4 [S], so keep **23.05.4 as the fallback**.
4. Verify the Wi-Fi knobs:
   ```bash
   iw phy | grep -iE 'AIRTIME_FAIRNESS|AQL'                 # capability
   iw dev <wlan> station set <MAC> airtime_weight 512       # must not error
   iw dev <wlan> station dump | grep -i 'airtime weight'    # read back
   ```
5. Configure it as a **dumb AP**: bridged, no NAT or DHCP, `airtime_mode 0`.
   - SSIDs: "Home" (2.4 + 5 GHz, 802.11k/v) and "Home-IoT" (2.4 GHz, WPA2-only, isolated).
   - See `research/06_cs3_band_ssid_strategy.md` for the full SSID settings.

## 1. What we already have

| Device | What it is | Use in LagLens |
|---|---|---|
| **JioFiber JCOW407-IN** (Jio, **30 Mbps**) | ISP ONT + router; admin access confirmed | **WAN-1.** Wi-Fi off during tests so clients can't bypass our shaper. Double NAT is fine |
| **ZTE ZXHN F670L** (Airtel, **40 Mbps**, active) | ISP GPON ONT; admin access confirmed | **WAN-2**: a real second line for the multi-path demo. Wi-Fi off during tests |
| **MacBook (M5) + UTM Linux VM** | ARM64 Linux VM | **LagLens router + controller** (see §2), plus the netns testbed and test servers |
| **3 × USB-C → Ethernet adapters** | Owned | One each for WAN-1, WAN-2 and the LAN to the AP |
| **ESP32-S3 Mini** | 2.4 GHz-only Wi-Fi microcontroller | (a) IoT device on Home-IoT; (b) a *deliberately slow* legacy station for the airtime-hog demo (`esp_wifi_set_protocol(WIFI_IF_STA, WIFI_PROTOCOL_11B)`, ESP-IDF API [S]; check the return value), with legacy rates allowed on the AP for that run; (c) a game-like UDP 60 pps source |
| TP-Link TD-W8968, iBall Baton, Beetel 450TC1 | Old ADSL routers, no usable OpenWrt/mt76 | Retire (TD-W8968 can be a stock-firmware "separate router" prop at most) |

**VM check:** run `sudo modprobe sch_cake sch_netem ifb`. On Ubuntu, if a module is missing, run `sudo apt install linux-modules-extra-$(uname -r)` and retry.

## 2. Round-2 demo topology (primary plan, matches the slide)

```
Jio box (Wi-Fi OFF) ──── USB-LAN #1 ──┐
                                       ├─► MacBook ▸ UTM Linux VM = LagLens router + controller
Airtel ZTE (Wi-Fi OFF) ─ USB-LAN #2 ──┘     CAKE per WAN + IFB · nft marks · ip rule (per-flow WAN choice)
                                            collector · classifier · estimator · locator · dashboard
                                            irtt/netperf servers · netns testbed (EMULATED runs)
                                       │ USB-LAN #3 (LAN)
                                       ▼
                 TP-Link Archer AX23 v1/v1.20, OpenWrt, dumb AP (mt76)
                 ├─ 5 GHz "Home": phone (WebRTC call), laptop (game + download)
                 └─ 2.4 GHz "Home-IoT" (WPA2): ESP32-S3 (IoT / slow 11b station), TV
                 airtime weight · per-station AQL · 802.11v  ◄── driven by the VM over SSH/ubus
```

**Wiring the VM.** Give the UTM VM one network device per USB-C adapter: either USB passthrough (QEMU backend) or bridged mode bound to each host interface. Verify both on day 1 [K]. Three adapters need three free USB-C ports, or a hub.

**Fallback (if the VM router is unstable).** The AX23 becomes the gateway:
- Jio goes on its WAN port, and one LAN port is remapped as WAN-2 for Airtel.
- CAKE runs on each WAN; at ≤ 40 Mbps per line the MT7621 copes.
- The VM stays as controller and analytics, pushing settings over SSH/ubus.

**Why the split RTT still works.** The AP bridges Wi-Fi traffic to the VM, so the VM sees both legs of every flow. The "home leg" then includes the Wi-Fi hop, which is exactly what we want to isolate.

## 3. Inputs resolved (1 Nov)

| Question | Answer |
|---|---|
| Line speeds | Jio 30 Mbps, Airtel 40 Mbps, **both active** |
| Admin access | Yes, both ISP boxes; their Wi-Fi can be switched off |
| Microcontroller | ESP32-S3 Mini |
| VM | UTM |
| USB-C Ethernet adapters | 3 |
| Budget | About ₹1k, free preferred; **AX23 accepted as the one paid item** |
