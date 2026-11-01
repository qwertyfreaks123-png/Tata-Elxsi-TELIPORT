# 05 · Evidence plan: real numbers before the deadline (optional but powerful)

**Status (1 Nov):** no spike was run before the Round-1 deadline, so the submitted slide uses *targets only*. Spikes A, B and C move to Round-2 week 0 (5–13 Nov); Spike C uses the Archer AX23 v1/v1.20 once it is flashed.

**Rule:** a number goes on the slide **only if measured**, with N, the setup and the label (EMULATED / real home). If a spike fails or shows nothing, the slide uses *targets* instead. Never extrapolate.

## Spike A: "Where does our home's lag live?" (about 2 h, needs a Linux laptop)

**Tool:** `research/tools/split_rtt.py` (stdlib Python; tested on a synthetic capture).

**Steps**
1. Share internet over the laptop's Wi-Fi hotspot (NetworkManager usually gives `10.42.0.0/24`; check with `ip addr`).
2. Capture on the hotspot interface:
   ```bash
   sudo tcpdump -i wlan0 -s 128 -w cap.pcap tcp
   ```
3. Use a client (phone or second laptop) for a video call or large download. Note the times of these events:
   - walk to a far room;
   - microwave on;
   - start a big upload on another device.
4. Analyse:
   ```bash
   python3 research/tools/split_rtt.py cap.pcap --lan 10.42.0.0/24 --csv split.csv
   ```
5. Plot `split.csv` (home vs internet min-RTT per second) in a spreadsheet.

**Slide use (zone ①)**
- If the home side dominates during the events: *"In our home, home-side delay exceeded internet-side in X of Y loaded seconds (N = … s, real Wi-Fi)."*
- Otherwise, say nothing and keep the study citation.

**Limits:** TCP with timestamps only (Windows clients often lack them); per-second minimum filters delayed ACKs.

## Spike B: "Bufferbloat and the deterministic baseline" (about 1–2 h, Linux laptop, root)

**Tool:** `submission/evidence/testbed.sh`.

**What's been validated so far:** topology, routing, iperf3 load and probe collection were tested in our build container. That container has no `sch_cake`, `netem` or IPv6, so the CAKE arm and base RTT were **not** exercised there. A stock Ubuntu/Fedora laptop kernel has all of them.

```bash
cd submission/evidence
sudo apt install iproute2 iperf3 iputils-ping            # Ubuntu
sudo DOWN=100mbit UP=20mbit BASE_DELAY=20ms ./testbed.sh up
sudo ./testbed.sh run none     # bloated ISP FIFO, no QoS
sudo ./testbed.sh run cake     # CAKE diffserv4 on router (egress + IFB ingress) at 90 % of line
sudo ./testbed.sh step 20mbit && sudo ./testbed.sh run none   # optional: low-rate line
sudo ./testbed.sh down
```

**Output:** each run writes `results/<time>-<mode>/summary.json` with p50/p95/p99 idle vs load, jitter, goodput and *latency increase under load*.

**Repeat:** each arm ≥ 5 times. Report the median and range.

**Slide use (zone ⑤):**
> *"Emulated 100/20 Mbps line, 4-flow download: call-probe p95 added latency **X ms (no QoS) → Y ms (static CAKE)**, goodput A → B Mbps (N = 5, EMULATED)."*

This proves we understand the problem and have a working baseline. LagLens's own gains are Round-2 targets.

**Caution:** ICMP ping is the call proxy here. In Round 2, switch to irtt (UDP) and real WebRTC.

## Spike C (only if a real OpenWrt mt76 router is available): Wi-Fi knob check (30 min)

```bash
iw phy | grep -iE 'AIRTIME_FAIRNESS|AQL'                      # capability
iw dev wlan0 station set <MAC> airtime_weight 512             # should not error
iw dev wlan0 station dump | grep -i 'airtime weight'          # read back
```

**Slide use (zone ⑦):** *"Airtime control verified on our OpenWrt 25.12 router (mt76)."* Otherwise leave it as a Round-2 task.

## Not doing before Round 1

Full LagLens build, ML training, multipath. These are Round-2 work; the slide marks them as targets or plan.
