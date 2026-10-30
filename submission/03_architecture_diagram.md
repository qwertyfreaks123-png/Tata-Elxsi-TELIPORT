# 03 · Architecture diagram spec (hero zone ③, about 6.4 × 3.9 in)

Build it as native PowerPoint shapes. Use left-to-right flow, then a loop-back arrow.

| Element | Style |
|---|---|
| Boxes | Rounded rectangles, 9–10 pt labels |
| "NEW" badge | Orange pill, top-right of the box |
| Reused building blocks | Grey italic sub-labels |
| Data flow | Thin grey arrows |
| Control flow | Solid blue arrows |
| Prove → rollback | Dashed red arrow |

## Layout (lanes = brief's O6 layers)

```
 DEVICE        │ EDGE: home router (OpenWrt/RDK-B)                                   │ NETWORK
───────────────┼──────────────────────────────────────────────────────────────────────┼─────────────
 Work laptop   │  ┌─SENSE────────────┐   ┌─UNDERSTAND──────────┐   ┌─LOCATE  NEW────┐ │ WAN-1 (ISP)
 3× Smart TV   │  │split-RTT home|net│──►│classifier+confidence│──►│WAN↓/WAN↑/Wi-Fi │ │ ISP buffer
 Console       │  │OWD·jitter·loss   │   │abstain·user correct │   │station/uploader│ │ (bufferbloat)
 IoT (2.4 GHz) │  │tin stats·Wi-Fi   │   └─────────────────────┘   └───────┬────────┘ │
               │  │ePPing·irtt·tc·iw │   ┌─ESTIMATE────────────┐           │          │ WAN-2 (opt.)
               │  └──────────────────┘   │capacity per WAN     │──────────►│          │ phone/5G
               │                         │change-point+delay   │   ┌───────▼────────┐ │
               │                         └─────────────────────┘   │DECIDE          │ │
               │  ┌─ACT───────────────────────────────────────┐    │intent+guardrail│ │
   ◄═══Wi-Fi═══╪══│Wi-Fi NEW: airtime weight·AQL·802.11v      │◄───│TTL·≤2·floors   │ │
   ◄═══LAN═════╪══│Line: CAKE diffserv4 + IFB · nft marks     │    └────────────────┘ │
               │  │Path NEW: per-flow 2nd WAN (ip rule)       │════════════════════════╪══► WAN-1/2
               │  └─────────────┬─────────────────────────────┘                       │
               │  ┌─PROVE-or-ROLLBACK NEW──▼──────────────────┐                       │
               │  │apply→health check→keep | revert (dashed)  │                       │
               │  │watchdog→static CAKE · app QoE (WebRTC)    │                       │
               │  └───────────────────────────────────────────┘                       │
───────────────┼──────────────────────────────────────────────────────────────────────┼─────────────
 DATA: time series + decision log (JSONL)   ANALYTICS: models + attribution   UI: "Boost my call 60 min"
 OPERATOR: TR-181 Device.QoS + USP (OBUSPA) · X_ extension for CAKE/airtime → iCX-style QoE, fewer truck rolls
```

## Mermaid draft (for quick iteration; final version must be native shapes)

```mermaid
flowchart LR
  subgraph Devices
    L[Work laptop] --- T[3x TV] --- G[Console] --- I[IoT 2.4GHz]
  end
  subgraph Router["Edge: home router"]
    S[Sense: split-RTT, OWD, tin + Wi-Fi stats] --> U[Understand: classifier + confidence/abstain]
    S --> E[Estimate: capacity per WAN]
    U --> LOC[Locate NEW: WAN / Wi-Fi station / uploader]
    E --> LOC
    LOC --> D[Decide: intent + guardrails]
    D --> A1[Act: CAKE diffserv4 + IFB]
    D --> A2[Act NEW: airtime + AQL + 802.11v]
    D --> A3[Act NEW: per-flow 2nd WAN]
    A1 & A2 & A3 --> P[Prove-or-rollback NEW]
    P -. revert .-> D
  end
  Router --> W1[WAN-1 ISP]
  Router -.-> W2[WAN-2 phone/5G]
  P --> UI[Intent UI + dashboard]
  P --> OP[Operator: TR-181 + USP]
```

## Callouts (tiny 8–9 pt notes next to boxes, max 5)

1. "Headers & timing only: no decryption" (on Understand).
2. "Kernel tin floors → no starvation" (on Act/Line).
3. "Driver capability check → fallback" (on Act/Wi-Fi).
4. "Reboot or crash = safe baseline" (on Prove-or-rollback).
5. "Baseline: cake-autorate" (on Estimate).
