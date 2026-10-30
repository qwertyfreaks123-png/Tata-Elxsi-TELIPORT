# Emulated home testbed (Spike B)

`testbed.sh` builds `cli ── rtr ── isp ── srv` with Linux network namespaces. The `isp` namespace models a line with an oversized FIFO buffer (bufferbloat). It then measures a call-like ping probe, first idle and then during a 4-flow download. The comparison is no QoS vs CAKE on the router (upload on egress, download via IFB `ingress`, both at 90% of the line rate).

**What has been checked (30 Oct)**

| Item | Status |
|---|---|
| Script syntax, namespace topology, routing, iperf3 load, probe collection, `summarize.py` | Tested in our build container |
| CAKE arm, netem base delay, IPv6 | **Not tested**: that kernel lacks `sch_cake`, `netem` and IPv6. A normal Ubuntu/Fedora laptop kernel has all three, so run it there |
| No-QoS numbers from the container | Not representative (no base RTT). **Use only laptop results** |

**Commands:** see `../05_evidence_plan.md`, Spike B.

**Requirements:** root, `iproute2`, `iperf3`, `iputils-ping`, Python 3.

**Labelling:** every result is EMULATED and must be labelled that way on the slide.
