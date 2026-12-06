# 01 · Concept lock: what we submit (CS3)

> **Round-1 record.** The current solution, including the PC gateway, the borrowed AP and the capability levels, is in `00_SOLUTION.md`. The hardware section below is out of date.

*Locked 30 Oct 2026 for Round 1 (deadline **1 Nov 2026, 23:59 IST**, confirmed on the portal). Built from `research/01`–`09`.*

## The one-liners

| Use | Text |
|---|---|
| **Name** | **LagLens: an adaptive, intent-aware QoS engine for mixed home broadband** |
| **Tagline** | *Fix lag where it lives.* Payload-free · bounded & reversible · proven against a deterministic baseline |
| **Insight** (the sentence judges must remember) | Most "slow internet" moments are not the internet. Today's best open QoS (CAKE + autorate) only manages the WAN line and is blind to Wi-Fi. LagLens first **locates** where the delay is (line, Wi-Fi, which device, or an uploader at home), then acts **at that layer**, then **proves** it helped or rolls back. |

## Problem statement in our words (brief → our framing)

- One broadband line and one Wi-Fi network carry calls, games, three TVs, downloads, backups and IoT at the same time.
- Static priority rules can't know what matters *right now*. Large queues add delay and jitter even when throughput looks high.
- The controller must:
  - classify **without reading payloads**;
  - estimate capacity;
  - shape traffic and stay fair (**no starvation**);
  - honour **temporary intent** ("prioritise my work call");
  - verify that the **user experience improved**;
  - beat a **deterministic baseline**;
  - stay **bounded, observable and reversible**.

## What LagLens does: the loop

**SENSE → UNDERSTAND → LOCATE → DECIDE → ACT → PROVE** (with commit-or-rollback)

| Stage | What it does | Built on |
|---|---|---|
| Sense | Passive split-RTT per device (home leg vs internet leg); one-way delay, jitter and loss probes; CAKE per-tin queue stats; Wi-Fi station stats | ePPing, irtt, `tc -s`, `iw` |
| Understand | Header/timing-only flow classifier with calibrated confidence and an **abstain** path; user corrections apply to live flows | nfstream features, LightGBM, MAPIE |
| Estimate | Capacity per WAN from delay plus change-point detection | Compared against cake-autorate |
| Locate | Verdict: WAN-down / WAN-up / Wi-Fi (station X) / in-home uploader, with confidence | **New** |
| Decide | Intent + context → policy, inside guardrails (TTL, ≤2 boosts, kernel tin floors) | |
| Act (three layers) | **Line:** CAKE diffserv4 + IFB ingress + nft marks / `ctinfo`. **Wi-Fi:** per-station airtime weight + per-station AQL + 802.11v hint. **Path (optional):** per-flow choice of a second WAN | **Wi-Fi + path actions are new** |
| Prove | Apply → health check → keep or **roll back**; watchdog → static CAKE; app-truth QoE (WebRTC stats) | **New** |

## Our differentiators (in priority order on the slide)

1. **Bottleneck location before action.** WAN-only QoS (the current state of the art) cannot fix a Wi-Fi-bottlenecked home. We show where the lag lives, per device.
2. **Cross-layer, bounded action.** The same intent acts on the line (CAKE), the air (airtime/AQL) and the path. Every change has a TTL and floors, and is reversible.
3. **Prove-or-rollback.** Changes are kept only if a health check confirms improvement. A reboot or crash returns the router to the safe baseline. Verification uses the apps' own QoE, not just pings.
4. **AI only where it beats the rules**, each AI part with a named deterministic baseline:
   - classifier vs port/pps rules;
   - attribution vs threshold rules;
   - change-point estimator vs cake-autorate.
5. **Operator-ready.** Maps to TR-181 `Device.QoS` + TR-369/USP (OBUSPA), and proposes a vendor extension for CAKE/airtime, which the standard lacks. This fits RDK-B/prpl gateways and iCX-style "fewer truck rolls".

## Scope

| On the slide (core) | One line only (extension) | Kept for Round 2 / Q&A |
|---|---|---|
| Three brief scenarios (ISO + call; 100→20 Mbps; 3 TVs + game) | Second internet path (class-aware steering, Plexo idea done right) | Per-app endpoint agent (Linux cgroups) |
| Wi-Fi bottleneck scenario (our differentiator) | Separate-SSID/band policy (IoT 2.4 GHz SSID) | Bonding / duplication (engarde), MPTCP |
| AI vs baseline table, safety, evidence plan | TR-181/USP mapping | L4S/DualPI2 (kernel 6.17+) |

## What we will NOT claim

- No certification, no ₹/$ savings, no % improvement that we haven't measured. Numbers are either **measured (with N, labelled EMULATED/real)** or **targets**.
- No decryption and no DPI at runtime. DPI tools (nDPI/Zeek/JA4) are used only as **offline lab labellers**.
- No claim of uplink airtime control (the AP schedules downlink).
- We do not name competitors on the slide.

## Hardware and software we commit to

- **Prototype:**
  - netns emulation on a laptop (labelled EMULATED);
  - **two WANs from Jio and Airtel mobile data (SIM)**, phones on USB tethering, so no second broadband line is needed;
  - **an OpenWrt mt76 router (GL.iNet Flint 2)** as the gateway: CAKE per WAN, per-flow WAN choice and Wi-Fi airtime/AQL in one box;
  - **TP-Link Archer AX23 v1/v1.20 (OpenWrt, mt76) as a second AP** for 802.11v roaming tests; the UTM Linux VM is the controller (see `08_hardware_plan.md`);
  - real WebRTC and DASH clients.
- **Stack:** Linux, CAKE, nftables/conntrack, IFB, mac80211 airtime/AQL, hostapd, ePPing, irtt, flent, LightGBM, Prometheus/Grafana. Versions are listed in `02_slide_blueprint.md`.
