# RESUME CONTEXT: Team Freaks · LagLens (TELIPORT S4, Case Study 3)

*Written 11 Dec 2026 to continue in a new chat. Paste the **Starter prompt** (§16) plus this file into the new chat.*

---

## 1. One-paragraph summary
We are **Team Freaks**, competing in **Tata Elxsi TELIPORT Season 4**, **Case Study 3 (MCV): "Adaptive QoS Engine for Mixed Home Broadband Traffic."** Our solution is **LagLens**: home-gateway software that **finds where lag comes from** (line download/upload, a home uploader, the Wi-Fi/a slow device, or outside the home) and **fixes it at that layer**:
- CAKE priority lanes and shaping on the line;
- per-device Wi-Fi airtime;
- moving bulk traffic to a second connection.

It then **verifies** the change (keep or roll back) and **explains** each decision in plain English (the "Lag Report").

Round 1 (one-slider) was submitted and we were shortlisted. **Round 2 is in progress**: **10-slide PPT + 3-minute video + prototype**, deadline **Sat 13 Dec 2026, 23:59 IST** (target: submit by **18:00**).

## 2. Team (public details only; phone numbers deliberately never stored)
- **Uma Sai Sri Masina:** Team Lead, roll **2023000511**, B.Tech CSE (Cyber Security), 4th year. **Builds everything** (Kiro on the Mac).
- **Movva Chenna Kesav:** roll **2023000452**, B.Tech CSE (AI & ML), 4th year. **Helps only on test day** (runs client devices).
- College: GITAM (Gandhi Institute of Technology and Management), Visakhapatnam.

## 3. Repositories and paths
| What | Where |
|---|---|
| **Planning/research repo** | `github.com/qwertyfreaks123-png/Tata-Elxsi-TELIPORT` (branch `main`; Claude's working branch `claude/quirky-pasteur-roqntl`). Has `research/01–10`, `submission/` (Round-1 files, `00_SOLUTION.md`, borrow list xlsx) and **`laglens-build/`** (the build kit) |
| **Build repo (private)** | `github.com/Umasaisrimasina/Laglens`. The repo root = the contents of `laglens-build/`. Claude can't read it (private); grant access via claude.ai/connect-github + install the Claude GitHub App on Laglens if needed |
| Mac path | `/Users/uma/Documents/LagLens/Tata-Elxsi-TELIPORT-main/laglens-build` (a git repo, remote = Laglens) |
| VM path (planned) | `~/Laglens` inside the UTM Ubuntu VM |
| Build-repo commits | `61d6487` P1 (tag `p1-done`) · `f5438cb` P0/P1 wrap-up · `15a574c` P2 review record (tag `p2-done`) · `3cdb75d` P3 waves A–C · `f513502` level_override fix (**local; push pending**) |

## 4. Tools and how we work
- **Kiro** (AWS agentic IDE) on a **MacBook Air M5, 16 GB**. About **9,000 credits**.
  - **Auto** model by default.
  - The strongest model only for `[hard]` tasks after 2 failed attempts, real-kernel debugging, and the final review.
- **Kiro's sandbox has no network**: Kiro commits locally; **Uma pushes from her own Terminal** (`git push && git push --tags`). GitHub auth on the Mac uses a fine-grained PAT stored in the keychain (user Umasaisrimasina).
- Mac venv: **Python 3.15.2** (Homebrew isn't writable, so 3.12 couldn't be installed). ML training/recording runs in the **Ubuntu VM (Python 3.12)**, because LightGBM/scikit-learn wheels may lack 3.15.
- Workflow rules (in `.kiro/steering/`):
  - a fresh chat per task; read `INDEX.md` first;
  - parallel sub-agents sized by Mac memory pressure (not a fixed number);
  - **basic important tests only; review only when a test fails**;
  - commit after every task;
  - update `STATUS.md`, `INDEX.md`, `HANDOFF.md`, and the spec `tasks.md`.

## 5. Hardware
| Device | Owner | Role |
|---|---|---|
| PC: i7-8700, 24 GB, 512 GB NVMe, GT 1030, Windows | Uma | LagLens gateway for the full lab matrix (P5) + real home (P6). **D14 = Ubuntu VM on the PC's Windows** (not dual boot): use VMware Workstation or VirtualBox (not Hyper-V), **USB passthrough** for the tethered phone/UE300/ALFA, **bridged** adapter on the PC Ethernet; label results "REAL HOME (gateway in VM)" |
| MacBook Air M5 16 GB | Uma | Kiro; **UTM Ubuntu Server 24.04 ARM64 VM** (4 GB RAM, 4 cores, 30 GB) for the lab while building; call client; screen recording |
| ESP32-S3 Mini | Uma | IoT / deliberately slow 802.11b station (Wi-Fi airtime-hog test) |
| Jio router (fibre) | Uma | WAN option; or a plain Wi-Fi AP with its DHCP off (Topology A) |
| Galaxy Book5 360, Vivobook 16X K3605VC | Kesav | Test-day clients (game, download) |
| Airtel router + neighbour's Jio | Kesav | Not used in the plan |
| Phones with Jio/Airtel SIMs | both | WAN via USB tethering (mobile data = like 5G FWA homes) |
| **To borrow** (`laglens-build/docs/reference/borrow_list.md` + xlsx) | — | Wi-Fi with per-device airtime: **GL.iNet Beryl AX (GL-MT3000)** or **Flint 2 (GL-MT6000)** as a plain AP, **or ALFA AWUS036ACM (MT7612U)** in the PC. Also a TP-Link UE300 / USB-C→A adapter (second Ethernet port), Cat6, USB-C data cables. **Avoid** Qualcomm/Broadcom routers, Archer AX23 v2, MT7921AU adapters |

## 6. Solution in brief (full: `laglens-build/docs/00_SOLUTION.md`)
- **Loop (every 1 s):** Monitor → Understand (LightGBM vs rule baseline, abstain on low confidence, user correction) → Locate (rules: LINE_DOWN / LINE_UP / HOME_UPLOADER / WIFI_STATION / ISP_PATH) → Estimate (delay-based + CUSUM change-point vs cake-autorate) → Decide (guardrails) → Adapt → Verify (keep/rollback, bulk guard = no starvation, safe mode) → Explain (Lag Report).
- **Enforcement:**
  - CAKE diffserv4 on WAN egress (upload) and an IFB (download), with ctinfo restoring DSCP from conntrack marks (`ct mark` low byte = DSCP | 0x80);
  - nftables `inet laglens` sets with timeouts (IPv4 + IPv6), marks per class;
  - airtime weights via `iw`;
  - path via `ip rule` fwmark 0x200 → table 200 (new connections only).
- **Capability levels:** FULL (mt76 airtime), PARTIAL (gateway Wi-Fi without airtime: DSCP→WMM + advice), ADDON (separate box, line only), DIAGNOSE (observe + explain). Same code; a probe sets the level.
- **Deployment story:** the ISP pushes LagLens to RDK-B/prplOS gateways over TR-069/TR-369 (USP), TR-181 vendor extension, prpl LCM container. It complements Tata Elxsi's **Smart Executor** (measures experience; LagLens fixes it on the gateway).
- **Dashboard:** plain **white/black/grey**, system fonts, canvas charts, no CDN. Shows latency, jitter, loss, throughput, queue delay per tin, Jain fairness, verdict, Lag Reports, "Boost my call N min". The API binds to localhost; LAN access needs the `LAGLENS_TOKEN` env var.

## 7. Build kit layout (in the build repo = `laglens-build/`)
- `README.md`, `INDEX.md` (where everything is), `STATUS.md` (checklist), `DECISIONS.md` (D1–D17), `HANDOFF.md` (session notes), `AGENTS.md`.
- `.kiro/steering/`: product, tech, structure, testing, security, ui-style, workflow.
- `.kiro/specs/01-foundation … 08-deliverables/`: requirements / design / tasks.
- `phases/P0…P8_*.md`: a runbook per phase (requirements R<phase>.<n>, steps, Kiro prompt, exit checklist).
- `docs/`:
  - `00` solution · `01` setup (PC, UTM VM, topologies) · `02` modules & interfaces (contracts, config, log, command recipes §6, API) · `03` build plan;
  - `04` test plan · `05` deck & video · `06` deliverables checklist;
  - `07` HLD · `08` LLD · `09` security · `10` UI style · `11` Kiro workflow · `12` test-device kit · `13` risks;
  - `reference/` (brief PDF, Round-1 slide, research, borrow list, judge Q&A).
- `fixtures/` (synthetic tool outputs + EXPECTED.md), `configs/lab.json`, `configs/home_pc.json` (placeholders; real = `*.local.json`, git-ignored), `lab/testbed.sh` (netns: `ll-cli`–`ll-rtr`–`ll-isp`–`ll-srv`), `lab/summarize.py`, `tools/split_rtt.py`, `deck/` (template).
- Code: `laglens/core|parsers|metrics|net|sense|brain|act|ui`, `daemon.py`, `__main__.py`, `deploy/`, `tests/`, `scripts/test.sh`.

## 8. Phases and schedule
| Phase | What | Target | Status |
|---|---|---|---|
| P0 | Setup: Kiro, UTM VM, PC Ubuntu VM, checks, decisions | Wed 10 Dec | **Partly**: Kiro ✓, venv ✓ (3.15), git ✓; **UTM VM ✗, PC VM ✗, lab baseline ✗, real fixtures ✗** |
| P1 | Spec 01 Foundation | Wed night | ✅ 8/8, 45 tests (tag p1-done) |
| P2 | Specs 02 Sense + 03 Brain | Thu early | ✅ 99 passed, 5 skipped (the real-fixture tests); R2.1 = synthetic only (tag p2-done) |
| P3 | Spec 04 Act & safety | Thu morning | **In progress:** tasks 1–5 + 7 done (177 passed, 5 skipped). **Next: task 6 (VM real-kernel run), task 8, task 9 (S1 smoke)** |
| P4 | Specs 05 UI + 06 Experiments + 07 ML | Thu afternoon–evening | — |
| P5 | Full lab matrix on the PC → REPORT.md | Thu night → Fri morning | — |
| P6 | Test day with Kesav (real home, Wi-Fi, recordings); **code freeze Fri 18:00** | Fri 10:00–15:00 | — |
| P7 | Spec 08: SETUP, LICENSES, diagram, deck | Fri evening | — |
| P8 | Video edit + final checks + **submit by Sat 18:00** | Sat | — |

**Cut order if late:** S5 → autorate arm → MLLocator → S3 extra namespaces → LightGBM. Never cut safety, rollback or honest labels.

## 9. Decisions made so far
- `DECISIONS.md` **D1, D14, D15, D16 are answered by Uma** (D14 = Ubuntu VM on the PC's Windows). Check the file for the exact answers.
- Approved in chat:
  - **dashboard token from the `LAGLENS_TOKEN` env var** (the daemon exits with code 2 if the host isn't loopback and no token is set);
  - **Lag Report carried in `verify.report`** (no separate event);
  - **`level_override` = null or a Level name** (FULL/PARTIAL/ADDON/DIAGNOSE, case-insensitive; ints 0–3 as an alias), done in `f513502`.
- Extra optional args in `laglens/net/commands.py`: `fallback=False`, `prev_kbit=None`, `default_weight=256` (documented in `docs/08` §1).
- Video approach: **demo-led** (about two-thirds live demo clips recorded during testing + short slide bridges), captions, ≤ 3:00; the deck is built by Kiro (python-pptx from the template), then polished by hand.
- **Open:** D2 (Topology A vs B, by Thu 12:00), **D3 Wi-Fi device (by Thu 18:00)**, D4–D13, D17 (the recommendations apply if left blank).

## 10. Open items right now (in order)
1. **Push `f513502`** from the Mac: `cd /Users/uma/Documents/LagLens/Tata-Elxsi-TELIPORT-main/laglens-build && git push`
2. **Set up the UTM Ubuntu VM on the Mac** (§14). It's needed now for P3 task 6.
3. **Run P3 task 6 in the VM** (§15) → paste the outputs to Kiro → Kiro fixes any rejected tc/nft recipe (`laglens/net/commands.py` + `docs/02` §6).
4. Then task 8 (Kiro writes the commands) and task 9 (S1 smoke: none vs laglens, 1 run each) → push, tag `p3-done`.
5. In the VM: **lab baseline** (5 × none + 5 × cake → `results/lab-baseline/`) and **`fixtures/real_*` captures** (`docs/01` §4). This un-skips the 5 tests.
6. **Wi-Fi lender** (D3) by Thu 18:00; adapter for Topology B (D2).
7. Set up the **PC's Ubuntu VM** (VMware/VirtualBox) before P5.
8. Continue P4 → P8 per `phases/`.

## 11. Honesty and safety rules (always)
- Never invent numbers. Results only from `results/` runs, labelled **EMULATED** or **REAL HOME** (+ "gateway in VM" where true), with N.
- Targets stay "target" until measured: S1 added latency p95 < 30 ms, ≥ 90% goodput, S2 settle < 5 s, Jain ≥ 0.9, CPU < 5%, locator F1 ≥ 0.8.
- No payload inspection. IPv4 + IPv6. Rollback + no starvation. Classifier confidence + correction. AI vs a deterministic baseline.
- No secrets, tokens, real MACs/IPs or phone numbers in git. Results anonymised.

## 12. Research facts usable in the deck (with sources in `laglens-build/docs/reference/round2_updates_and_ideas.md`)
- 41 of 47 measured homes hit a Wi-Fi bottleneck (arXiv:2311.05499).
- BLADE (USENIX NSDI 2026): the Wi-Fi AP is the main latency bottleneck for real-time apps; >5× tail-latency cut via contention control.
- India 5G FWA ≈ **13.7 M** homes (Jio ≈ 9.61 M, Airtel ≈ 4.11 M), TRAI October 2026 data.
- Tata Elxsi **Smart Executor** (AI experience assurance, RDK Global Summit, 14 Sep 2026); Tata Elxsi RDK-B on Qualcomm 5G FWA.
- cake-autorate: the maintainer says a release is overdue → pin a commit. cake_mq has a known low-throughput note → keep single-queue CAKE. OpenWrt ≥ 25.12.2 (fixes the 2.4 GHz latency bug). nDPI 6.0 licence change → offline labelling only.
- IETF responsiveness (RPM) as a user-friendly metric.

## 13. Round-1 artefacts (planning repo `submission/`)
- The final submitted one-slider: `Freaks_CS3_LagLens_Round1_final.pptx/.pdf` (technical version; SIM-data WANs; readable AI table; roll numbers Uma 2023000511, Chenna Kesav 2023000452).
- Also `00_SOLUTION.md`, `Freaks_Round2_Borrow_List.xlsx`, and a 9-slide plain-English deck (`Freaks_CS3_LagLens_Idea_Deck.pptx`) reusable for Round 2.

## 14. UTM Ubuntu VM setup (Mac, ~40–60 min)
1. Install UTM (mac.getutm.app). Download **Ubuntu Server 24.04 LTS ARM64** (ubuntu.com/download/server/arm).
2. UTM → Create → **Virtualize → Linux** → the ISO → **4096 MB RAM, 4 cores, 30 GB, Shared Network**.
3. Install with **OpenSSH server** ticked → reboot (remove the ISO if it loops back to the installer) → `ip -4 addr` to get the IP.
4. From the Mac Terminal: `ssh <user>@192.168.64.x`
5. `sudo apt update && sudo apt -y full-upgrade`
6. `sudo apt install -y git gh python3 python3-venv iproute2 iperf3 iputils-ping nftables conntrack tcpdump iw jq ethtool`
7. `sudo modprobe sch_cake sch_netem ifb act_ctinfo act_mirred nf_conntrack && echo MODULES_OK` (if it fails: `sudo apt install -y linux-modules-extra-$(uname -r)` and retry)
8. `sudo ip link add d0 type dummy && sudo ip link set d0 up && sudo tc qdisc add dev d0 root cake bandwidth 10mbit diffserv4 && echo CAKE_OK; sudo ip link del d0`
9. `gh auth login` (GitHub.com → HTTPS → browser; approve as Umasaisrimasina)
10. `cd ~ && git clone https://github.com/Umasaisrimasina/Laglens.git && cd Laglens && git log --oneline | head -3` (expect `f513502`)
11. Record the versions in `HANDOFF.md`: `uname -r; lsb_release -ds; tc -V; nft --version; iperf3 --version | head -1; python3 --version; conntrack --version`

## 15. P3 task 6 commands (VM, one command per line)
```
cd ~/Laglens && git pull && git log --oneline | head -3
sudo ./lab/testbed.sh down 2>/dev/null; sudo DOWN=100mbit UP=20mbit ./lab/testbed.sh up
sudo ip netns exec ll-rtr sh -c 'tc qdisc show; nft list ruleset; ip rule; ip -6 rule' > /tmp/before.txt 2>&1
mkdir -p results/live && sudo ip netns exec ll-rtr env PYTHONPATH=$PWD python3 -m laglens --config configs/lab.json --no-dashboard --seconds 20 2>&1 | tail -30
sudo ip netns exec ll-rtr sh -c 'tc qdisc show dev r1; tc qdisc show dev ifb-r1; nft list ruleset; ip rule'
sudo tail -n 30 results/live/decisions.jsonl
sudo ip netns exec ll-rtr env PYTHONPATH=$PWD python3 -m laglens --config configs/lab.json --reset 2>&1 | tail -10
sudo ip netns exec ll-rtr sh -c 'tc qdisc show; nft list ruleset; ip rule; ip -6 rule' > /tmp/after.txt 2>&1; diff /tmp/before.txt /tmp/after.txt && echo NO_TRACE_OK
sudo chown -R $USER results
```
Paste to Kiro:
- the 20 s run output;
- the qdisc/nft listing plus the `decisions.jsonl` tail;
- `NO_TRACE_OK` or the diff.

A diff showing only `noqueue` vs `fq_codel` is harmless.

## 16. Starter prompt for the new chat
```
I'm Uma (Team Freaks). We're building LagLens for Tata Elxsi TELIPORT S4, Case Study 3, Round 2
(10-slide PPT + 3-min video + prototype, deadline Sat 13 Dec 2026 23:59 IST, target 18:00).
I build with Kiro on my MacBook Air M5. My private build repo is Umasaisrimasina/Laglens; the planning
repo is qwertyfreaks123-png/Tata-Elxsi-TELIPORT (folder laglens-build/ = the build kit).
Read the attached RESUME_CONTEXT.md fully. It has the team, repos, decisions, hardware, phase status,
open items and next commands. We are in P3: tasks 1–5 and 7 done; next is task 6 in the UTM Ubuntu VM
on my Mac (not set up yet). Help me continue from §10 "Open items right now". Keep answers practical,
give one command per line, and never invent results.
```
