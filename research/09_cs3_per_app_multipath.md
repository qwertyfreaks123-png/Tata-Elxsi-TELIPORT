# CS3 idea: put the game on the fast path and the download on another, even on the same PC

*29 Oct 2026. Extends `05_cs3_multipath_extension.md` and `08_cs3_component_deepdive.md` (Part H).*

**How sources are tagged**
- **[V]**: read directly.
- **[S]**: from search summaries.
- **[K]**: background knowledge.

## 1. The idea, and the one rule that decides whether it works

**The idea.** A PC is gaming and downloading at the same time. It has several connections: LAN, Wi-Fi (perhaps a separate 2.4 GHz SSID) and mobile data. Send the game over the fastest, steadiest path and push the download onto another one.

**The rule.** Splitting traffic across paths only helps if the paths **don't share the same bottleneck**. The aim is not to pick "the slowest route" for the download. It is to put the download on a route that does not compete with the game.

| What the PC has | Do the paths share a bottleneck? | Does splitting help the game? |
|---|---|---|
| LAN + Wi-Fi (any SSID), **same router, one ISP** | **Yes**: both end up on the same internet line | **No**, for line congestion. Plexo's own README says Wi-Fi + Ethernet on the same router "doesn't [add speed]: both share one connection" [V]. Sending the download over 2.4 GHz only acts as a crude speed cap, and it **wastes 2.4 GHz airtime** that IoT devices need |
| LAN + Wi-Fi, same router, and **the PC's Wi-Fi is the bottleneck** | No, but the fix is simply "game on LAN" | Yes: the game goes on **wired LAN**. Community reports of PS5/PC lag spikes that vanish on Ethernet [S] |
| **LAN (fibre) + mobile data** (phone hotspot / USB 4G/5G) | **No**: different ISPs and different queues | **Yes**: game on fibre, download on mobile, within a data budget |
| **Two ISPs** (two WANs) | No | Yes: the same as router multi-WAN (`05`) |

**Conclusion.** Keep the idea, sharpened. Separate the *bottlenecks*, not the interfaces. On a single line, the router's CAKE lanes already separate the game from the download more precisely than a slow route would. They give the download full speed when the game is idle, and the game priority when it isn't.

## 2. Two places to do it

### A. On the router (the main design, works for every device)

The router sees **each connection separately**, even from a PC with one cable. So it can do this without touching the PC:

- **Game connection** (small regular UDP, about 60 pps) → **WAN-1 (fibre)**, Video lane, sticky for the whole session.
- **Download connections** (many bulk TCP/QUIC flows) → **WAN-2 (phone/5G)** within a data budget, **or** stay on WAN-1 in the Bulk lane if there is no budget.

How it's built:
- nftables marks per class, then `ip rule` / **pbr** (nftables-native) picks the WAN per connection, and conntrack keeps each connection on its path [V].
- Each WAN gets its own CAKE + cake-autorate [V].

This also works for consoles and TVs, which only ever have one connection.

### B. On the PC: optional "LagLens endpoint agent"

Use this only when the extra path is plugged into the **PC itself** (e.g. a phone USB-tethered to the PC), or for a demo.

**Linux (clean, open source; recommended for the demo)**
- Put the game and the downloader in separate **cgroups v2** (e.g. `systemd-run --scope`).
- nftables `socket cgroupv2` marks their packets (kernel ≥ 5.13) [S].
- `ip rule fwmark … table <iface>` routes each mark through a different interface, with SNAT/MASQUERADE on the alternate interface (the source address otherwise comes out wrong) [S].
- Simpler alternatives: `ip rule uidrange` per user [S], or binding the app directly (`curl --interface`, `aria2c --interface`) [K].
- Prior art: [mk-fg/systemd-cgroup-nftables-policy-manager](https://awesome.ecosyste.ms/projects/github.com%2Fmk-fg%2Fsystemd-cgroup-nftables-policy-manager), [blog walkthrough](https://blog.fraggod.net/2021/08/31/easy-control-over-applications-network-access-using-nftables-and-systemd-cgroup-v2-tree.html) [S].

**Windows (harder)**
- Per-process routing is not native. A dev.to post explains [why it "still doesn't exist"](https://dev.to/tu_tu_31597ec16f1d29e70da/why-per-process-networking-still-doesnt-exist-on-windows-27c2).
- Open-source building blocks exist [S]:
  - [katlogic/bindip](https://github.com/katlogic/bindip) (per-app source interface)
  - Mullvad's WFP split-tunnel driver ([win-split-tunnel](https://awesome.ecosyste.ms/projects/github.com%2Fmullvad%2Fwin-split-tunnel))
  - [policy-router-rs](https://awesome.ecosyste.ms/projects/github.com%2Fqqrm%2Fpolicy-router-rs), reported as MIT
- Treat Windows as a stretch goal. Check each licence before use.

**Bonus for the brief**
- The agent knows the **exact app** (process name), so it can label the router's classifier with ground truth. That improves accuracy (E1) and gives the correction loop real labels (K5).
- This must be **opt-in, on the owner's own device**, and send only the class (game/download), never the content (K1).

## 3. Safety and limits (K4, K10)

- **The game stays on one path for its whole session.** Changing IP mid-game can break the session or upset anti-cheat; we have no source for that, so treat it as an assumption. Only *new* download connections move.
- **Mobile data budget** (e.g. 2 GB per day); when it runs out, the download returns to WAN-1's Bulk lane.
- **Health check per path.** If WAN-2 or the hotspot dies, fall back to a single path automatically; a watchdog restores the default routes.
- **Keep DNS and routing symmetric per path**, with SNAT on the alternate interface.
- **Never starve the download.** It always keeps at least the Bulk lane share, or the mobile path.

## 4. How to prove it (one scenario, five configurations)

Scenario: **same PC, game + Steam-like download** (many TCP flows).

| Config | What it tests |
|---|---|
| a. LAN only, no QoS | Baseline pain |
| b. LAN only + router CAKE lanes | Classic QoS |
| c. Router per-connection split: download → WAN-2 (mobile) | Our router-level idea |
| d. Endpoint agent: game on LAN, download on phone tether | Device-level idea |
| e. Game on LAN, download on the same router's 2.4 GHz Wi-Fi | **Expected negative result**: shared bottleneck, plus wasted 2.4 GHz airtime |

**Metrics**
- Game: p50/p95/p99 RTT, jitter, loss.
- Download completion time.
- **Mobile MB used.**
- 2.4 GHz airtime used by the download, and the effect on IoT.
- CPU.

**Why config (e) is useful.** Showing a negative result honestly is a strong signal to judges: it shows you understand *why* the solution works.

## 5. Brief clauses served

| Clause | How this idea serves it |
|---|---|
| C5 | Intent ("gaming mode: move my download") |
| C3 | Queueing plus path choice |
| K4 | Download never starved |
| K10 | Bounded by budget, sticky, reversible |
| E2 | Game latency and jitter |
| E3 | Fairness |
| C1/K5 | Agent supplies true labels |
| O9 | Windows needs third-party drivers; mobile data costs money |
