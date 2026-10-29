# CS3 extension: using a second internet path (Plexo-style), done the QoS way

*29 Oct 2026. Builds on `02_cs3_innovation_playbook.md` (LagLens) and `04_cs3_open_source_landscape.md`.*

**Tags:**
- **[V]** — read directly (repo cloned / README / Makefile, 29 Oct).
- **[K]** — background knowledge, not re-fetched.

## 1. What Plexo actually does [V]

[anmolkapil/plexo](https://github.com/anmolkapil/plexo) is an MIT-licensed Electron desktop app (last commit 29 Oct 2026) that "download[s] files and torrents faster by combining all your internet connections".

- **Direct downloads:** it uses HTTP range requests. Chunks of the same file come over each network in parallel, and faster networks take more chunks. Near the end, idle streams "race" slow chunks.
- **Torrents:** it spreads peer connections across the networks.
- **Controls:** per-network speed limits, a **"Slow mode for calls and streaming"**, daily/weekly/monthly **data allowances**, and download schedules.
- **Its own stated limit:** "Plexo adds speed only when each network reaches the internet through its own connection" (e.g. home Wi-Fi plus a USB-tethered phone).
- **Scope:** it is an **endpoint application that speeds up its own downloads**. It is not a router QoS engine.

## 2. Can the idea be used for CS3? Yes, but not as "bond everything for maximum speed"

The brief says: "High throughput alone is insufficient if large queues introduce delay and jitter", and asks you to *protect interactive applications while bulk traffic still makes progress*. Naively bonding links works against that:

- **Per-packet bonding hurts calls.** Bonding a fibre path (about 5 ms) with a mobile path (tens of ms, variable) reorders packets and adds jitter. That is fine for a file, bad for a call or game.
- **A single TCP flow can't go faster than one link** without MPTCP or a proxy. Plexo gets around this by opening many range requests at the application level; a router can't do that for arbitrary apps.
- **Most homes have one ISP.** The realistic second path is a phone hotspot or a 5G FWA backup, which is *metered*.

**The useful adaptation is class-aware multipath.** The router uses the second path to *separate* traffic classes, not just to add speed:

| Traffic class | Path policy |
|---|---|
| Interactive (call, game) | Pinned to the most stable, lowest-latency path. Optionally **duplicated over both paths** during a "never drop my work call" intent (engarde-style redundant mode). This is bounded by a data budget. |
| Bulk (ISO download, backup, updates) | Offloaded to the secondary path, or spread per flow across both, which frees the primary path for interactive traffic. Scenario 1 is then solved by **separation**, not just priority. |
| Streaming (3 TVs) | Primary path with CAKE fairness. Spills to the secondary path only under pressure. |
| When the primary path degrades (scenario 2: 100→20 Mbps) or fails | Re-steer bulk away, re-shape each path to its new estimate, and fail interactive flows over in milliseconds. |
| Metered mobile path | Data-allowance budget, like Plexo's. Intent can authorise temporary use, e.g. "use mobile data for my call for 60 min, max 500 MB". |

This slots straight into LagLens: **"Fix lag where it lives, or route around it."**
- The bottleneck locator decides whether the problem is Wi-Fi, WAN-1 or WAN-2.
- The set of actions grows to include *path steering*, alongside CAKE shaping and Wi-Fi airtime.

## 3. Why it is worth it (and the risks)

**For:**
- **Not done by the visible rivals.**
  - aqose: no multi-WAN. [V]
  - IntentQoS emulates a **4G failover**, but there is still one active path after the failover. Its results report p99 after failover of 255 ms → 96 ms with its QoS. [V]
  - Simultaneous, class-aware use of two paths is open ground.
- **Fits the judges' world.**
  - RDK-B's [WAN Manager](https://github.com/rdkcentral/RdkWanManager) has interface groups (DOCSIS, EthWAN, GPON, Cellular), selection policies (AutoWAN, Parallel Scan) and a **failover policy between groups**: one active WAN, failover at runtime. [V README]
  - Tata Elxsi delivered RDK-B on 5G FWA (see `01_strategy_report.md` §2.4).
  - "Class-aware use of DOCSIS/GPON + 5G FWA at the same time" is therefore a natural, product-shaped extension.
- **Measurable against clear baselines.** See §5.

**Against:**
- **Scope.** The brief describes "a residential connection". Keep the core engine and all three brief scenarios working on **one link**, and present multipath as an *optional module*. Otherwise it reads as off-topic.
- **IPv6.** Two WANs usually mean two delegated prefixes. Source-address selection, NPTv6 or per-prefix policy routing add complexity (the brief requires IPv6 "where available"). List this as a limitation if it isn't solved.
- **Sticky flows.** A flow must stay on one path. Some services dislike the public IP changing mid-session, so steer per flow (conntrack-sticky), never per packet.
- **Duplication costs data.** Redundant mode doubles usage on both paths. It must be bounded by the intent's TTL and data budget.
- **Relays.** True aggregation or duplication *across* paths needs a relay endpoint (a VPS), as OpenMPTCProuter and engarde do. In emulation that is just another namespace. In production it is an operator-hosted service, which belongs under O9.

## 4. Open-source building blocks

| Tool | Licence · latest | What it is | How it helps CS3 | Caveats |
|---|---|---|---|---|
| **Plexo** [V] | MIT; commit 2026-10-29 | App-level multi-network download accelerator: range chunks per network, data allowances, "slow mode for calls" | Inspiration for **bulk offload** and **data budgets**. Its "slow mode for calls" is an example of an *endpoint cooperating* with QoS | Endpoint app only; speeds up only its own downloads |
| **mwan3** [V] | GPL-2.0; 2.12.5 (OpenWrt packages) | "Multiwan hotplug script with connection tracking support": per-rule policies, weights, failover, sticky flows | **Deterministic baseline** for multipath: static weighted/failover policies to compare against an adaptive, class-aware policy (C7). Policy routing on OpenWrt (K2) | Static rules; no per-class latency awareness. **Still iptables/ipset-based** (2.12.x): on 25.12, implement our policy with **pbr** (nftables-native) or our own nft marks + `ip rule`, and keep mwan3 as a conceptual baseline (see `08`) |
| **Linux policy routing** (`ip rule` + fwmark, nftables marks, conntrack) [K] | GPL-2.0 (kernel) | Per-flow path selection from a classifier mark | The actual actuator. The same nftables classifier that sets DSCP for CAKE also sets the path mark (C3/O2/K2) | Make rule changes transactional for rollback (K4/K10) |
| **cake-autorate** per WAN [V] | GPL-2.0 | Delay-based CAKE rate control, designed for LTE/Starlink/cable | One estimator and shaper **per path** (C2). The mobile path is exactly its target | Needs reflectors per path |
| **MPTCP** (Linux kernel, RFC 8684) [K] + **mptcpd** [V] | GPL-2.0 kernel; mptcpd BSD-3, v0.14 | Kernel multipath TCP; mptcpd is a userspace path manager with plugins (NetworkManager ≥ 1.40 can also configure MPTCP endpoints) | A single TCP flow uses both paths, but only if both ends speak MPTCP or traffic goes through a proxy/VPS | Most servers don't speak MPTCP; needs a relay |
| **OpenMPTCProuter** [V] | GPL-3.0; commit 2026-10-28 | OpenWrt-based "aggregate and encrypt multiple internet connections", terminated on a VPS; MPTCP, or MLVPN / Glorytun UDP multipath | A reference for full aggregation and the production picture (O6/O9) | Requires a VPS; aggregation-first, not latency-first |
| **engarde** [V] | GPL-2.0; commit 2026-04-05 | Sends every WireGuard UDP packet over **all** connections; the first copy wins and WireGuard drops duplicates ("Redundant Mode" bonding) | **Loss-proof work call**: duplicate only the call's packets during an intent; bounded by TTL and data budget (C5/K10) | "Absolutely yes" a bandwidth waste (its README); needs a WireGuard peer or relay |
| **RDK WanManager** [V] | Apache-2.0 | RDK-B WAN groups, selection policies, failover policy, RBUS/WebConfig | The production integration point; the extension is "per-class simultaneous use" beyond failover (O6) | One active WAN per group in its policies |

## 5. How to show it in the prototype (netns emulation, label it as emulation)

**Topology**
- Namespaces: `clients` → `router` → `isp1` (fibre-like, 100 Mbps, about 5 ms) and `isp2` (mobile-like, 20 Mbps, about 40 ms with jitter, metered) → `server`.
- Optionally add a `relay` namespace for the duplication demo.

**Router setup**
- One CAKE + estimator per WAN.
- An nftables classifier sets both a DSCP mark and a path mark.
- `ip rule fwmark … table wanN`, conntrack-sticky.
- NAT per WAN.

**Scenarios**
- The brief's three, on a single link first.
- Then:
  - **M1:** ISO download during a call, with two paths.
  - **M2:** WAN-1 drops from 100 to 20 Mbps.
  - **M3:** WAN-1 outage during a call (measure the failover gap).
  - **M4:** the mobile data budget runs out mid-download.

**Policies compared (C7)**

| Policy | Description |
|---|---|
| Single link + static CAKE | No second path at all |
| mwan3-style static weighted / failover | The deterministic multipath baseline |
| RDK-style failover only | One active WAN, switch on failure |
| **Class- and budget-aware adaptive steering (ours)** | The "AI" part: a path-selection policy under uncertainty, e.g. a contextual bandit over per-path RTT, jitter, loss and capacity, with conformal confidence; uncertain flows fall back to the deterministic rule |

**Metrics**
- Call p99 RTT, jitter and loss.
- Game p99.
- ISO completion time.
- Total goodput.
- **Mobile MB used.**
- Failover gap.
- Path-flap count.
- Jain's fairness index.

**Safety (K4/K10)**
- Path rules are applied as one transaction with a last-known-good copy.
- Data budget and duplication TTL are hard limits.
- On controller failure, conntrack-sticky routes stay and a watchdog restores "single primary + failover".

## 6. Bottom line

Use the Plexo *idea*, not its mechanism. A router can't chunk arbitrary apps' downloads. It **can** put bulk traffic and interactive traffic on different paths, duplicate a critical call's packets for a bounded time, and respect a mobile data budget.

Present it as an optional fourth action in LagLens, after WAN shaping, Wi-Fi airtime and intent: "route around the bottleneck". Measure it against mwan3 and RDK-style failover baselines. Keep the core single-link story intact for the brief's three scenarios.
