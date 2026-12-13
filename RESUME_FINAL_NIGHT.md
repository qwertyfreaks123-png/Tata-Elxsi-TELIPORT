# RESUME (final night): LagLens, TELIPORT S4 Round 2

*Written Sun 13 Dec 2026, about 19:45 IST; **updated about 20:05 IST** (Kiro's test scripts are ready). Paste this whole file into a new chat with the starter prompt at the bottom.*

## 0. The situation in 10 lines
- Team Freaks (Uma Sai Sri Masina, roll **2023000511**, Team Lead, B.Tech CSE Cyber Security, 4th year; Movva Chenna Kesav, roll **2023000452**, B.Tech CSE AI & ML, 4th year; GITAM Visakhapatnam). Tata Elxsi TELIPORT S4, **Case Study 3 (MCV): Adaptive QoS Engine for Mixed Home Broadband Traffic**.
- **Project: LagLens.** Home-gateway software that finds **where** lag comes from (line download/upload, a home uploader, Wi-Fi, outside the home) and fixes it at that layer:
  - CAKE priority lanes + shaping;
  - Wi-Fi airtime (needs mt76 hardware, which we don't have → locate + advise);
  - a second WAN.

  It then verifies (keep or roll back, safe mode) and explains each decision in plain English (the Lag Report). It has a white/black/grey dashboard and a "boost my call" button.
- **Deadline: TONIGHT 23:59 IST** (portal). **Upload by 23:00.**
- **Portal form:**
  - select **"Case Study 3_MCV_Adaptive QoS Engine for Mixed Home Broadband Traffic"**;
  - upload 1 = **PDF or presentation, max 10 MB** → upload `deck/LagLens_Round2.pdf`;
  - upload 2 = **video, max 50 MB**, about 3 min;
  - **there's no repo field**, so the repo link is on slide 10.
- Build repo (private): `github.com/Umasaisrimasina/Laglens`. Mac path `/Users/uma/Documents/LagLens/Tata-Elxsi-TELIPORT-main/laglens-build`. VM path `~/Laglens`. Kiro (on the Mac) **can't push**; Uma pushes from Terminal.
- Planning repo: `github.com/qwertyfreaks123-png/Tata-Elxsi-TELIPORT` (research, the Round-1 files, this file).
- **Done:**
  - all code phases (P1–P4);
  - deck `deck/LagLens_Round2.pptx` (10 slides, 1.01 MB);
  - `video/` (NARRATION.md, TELEPROMPTER.md, captions.srt, RECORDING_CHECKLIST.md, EDIT_GUIDE.md, assets/ with slide PNGs, caption cards, corner labels);
  - README.md, SETUP.md, FEATURES.md, SUBMISSION_CHECKLIST.md.
  - The consistency check found no mismatches.
- **Plan B test scripts are READY** (all 6 agents done; Mac tests: **489 OK**):
  - `lab/real_quick_orchestrator.sh`
  - `clients/quick_run.ps1`
  - `analysis/summarize_real_quick.py`
  - `configs/home_pc.local.json` (git-ignored: **copy it to the VM with scp**)
  - `docs/15_QUICK_REAL_TEST.md` (the runbook)
  - slide 7 "Planned vs Done" table (**variant A** = no numbers, already in place) and narration variants **A** (no real test) / **B** (real numbers, filled by Kiro only from `summary.json`)
  - updated `video/RECORDING_CHECKLIST.md` + `EDIT_GUIDE.md`
- **Not pushed yet (15 commits ahead of origin):** d38c275, e538a98, 7f0f53d, ae726a7, 7b96970, f6968dd, bc33c7d, 0a70b0b, 64a9b8a, 5d921cf, c8764eb, c1b1985, 2bbc7ee, a019aaf, fe60395.
- **Unverified in the VM** (nothing ran there yet): `ping -D` parsing, `jq` (needed by reset.sh), dnsmasq vs systemd-resolved on port 53, and the daemon's behaviour under load.
- **NO-GO moved to 20:25 IST (hard).** Everything after shifts by about 15 min; the upload target stays at 23:00.

## 1. Numbers we can use (ALL EMULATED, lab netns in the UTM Ubuntu VM, line 100/20 Mbps, base RTT 10 ms)
| Result | Value | Source |
|---|---|---|
| S1 (download during a call), added latency p95 | none **493.0 ms** · static CAKE **≈ 0** · LagLens **≈ 0** (N=3) | results_n3/20261212/REPORT.md |
| S1 goodput | LagLens **89.8%** of none (target was 90%) | same |
| S2 (line drops 100→20 Mbps) | LagLens settles in **2.0 s**; none and static **never settle**. Added p95 after the drop: LagLens 0.1 / static 499.8 / none 498.9 ms. Goodput: 30.7 / 45.8 / 49.6 Mbps (N=3) | results_s2ts/20261212/REPORT.md |
| Classifier (6-fold leave-one-session-out) | macro-F1: rules **0.458**, LightGBM **0.871**, LightGBM without the port feature **0.595** | results/ml/report.md |
| S3 (3 TVs + game, N=3) | LagLens = static | REPORT |
| Locator fault bench F (N=1) | home uploader **missed** | REPORT |
| S1 over IPv6 (N=1) | LagLens goodput 89.9% of none | REPORT |
| CPU | 0.25% (S1), 0.17% (S2) | REPORT |
| **REAL HOME** | **none yet.** Only if tonight's quick test produces `results/20261213/real_home_quick/summary.json` | — |

**Honesty rules:**
- Every number carries its label (EMULATED / REAL HOME) and N.
- Report what didn't favour us: LagLens = static in S1/S3; goodput 89.8% < the 90% target; the S2 gain cost goodput; the uploader was missed in F; the classifier's lead rests mostly on the port feature.
- Airtime control isn't demonstrated (no mt76 AP): show it as "locate + advise".
- Never show a target as a result.

## 2. Devices and their roles tonight (Plan B)
| Device | Role |
|---|---|
| **MacBook Air M5** | Host of the **UTM Ubuntu VM = the LagLens gateway**; runs Kiro; screen recording; dashboard viewer (SSH tunnel). Its own internet = the **neighbour's Jio Wi-Fi** |
| **UTM Ubuntu VM** | Gateway. **WAN_IF = enxa0cec8fddf40** (Belkin → Airtel), **LAN_IF = enx00e04c661dc2** (Honeywell → Galaxy Book). Management `enp0s1` 192.168.64.6 (SSH from the Mac). LAN 192.168.77.0/24, gateway 192.168.77.1 |
| **Belkin INC001** (USB-C on a Mac port) | WAN adapter, passed to the VM, cabled to **Airtel router LAN1** |
| **Honeywell HC000026 dock** (behind the Dell monitor hub) | LAN adapter, passed to the VM, cabled to the **Galaxy Book** (via the Dell DA310u). **Never to the Airtel router** |
| **Dell P3225QE monitor** | USB-C hub for the Mac. **Its own RJ45 stays unplugged from Airtel** (it would mix the Mac's traffic into the measured line) |
| **Galaxy Book5 360** + **Dell DA310u** | The test client: runs the downloads (`clients/quick_run.ps1`) behind the gateway. Wi-Fi OFF |
| **Airtel ZTE F670L** (40 Mbps) | The real internet line. **Only the Belkin cable connects to it** |
| **iPhone 11** | Camera: setup wide shot (tripod). Optional: video-call peer on **mobile data** |
| Vivobook, TP-Link, other phones/routers, Samsung watch | **Not used tonight** (the TP-Link 2-laptop plan was dropped for time) |

## 3. STEP-BY-STEP: set up the Samsung Galaxy Book5 360 (test laptop)
Do steps 1–7 **now**, while the VM is being prepared. Do steps 8–10 after the gateway is up.
1. **Power:** plug in the charger. Settings → System → Power → Screen and sleep → **Never** (while plugged in).
2. **Pause updates and sync:** Settings → Windows Update → **Pause for 1 week**; quit OneDrive (tray icon → Pause syncing → 24 h). Close other apps.
3. **Get the script while Wi-Fi is still on:**
   - in a browser, log in to GitHub as **Umasaisrimasina** → repo **Laglens** → `clients/quick_run.ps1` → **Raw** → save as `C:\laglens\quick_run.ps1`;
   - or copy it from the Mac with a USB stick or email it to yourself.
   - *The file is on GitHub only after the Mac runs `git push origin main`.*
4. **Check curl:** open PowerShell → `curl.exe --version`. It should print a version (built into Windows 11).
5. **Allow the script for this window only:** `Set-ExecutionPolicy -Scope Process Bypass` (answer **Y**).
6. **Turn Wi-Fi OFF** (quick settings) so the laptop **can't bypass** the gateway. Bluetooth tethering off, no phone hotspot.
7. **Cable:** plug the **Dell DA310u** into the Galaxy Book's USB-C → Ethernet cable from the **DA310u RJ45** to the **Honeywell dock's RJ45**. Settings → Network & internet → **Ethernet** should appear.
8. **After the gateway is up:** in PowerShell, `ipconfig`. The Ethernet adapter should have **192.168.77.1xx** with gateway **192.168.77.1**.
   - **If there's no address:** Settings → Network & internet → Ethernet → IP assignment → **Edit → Manual → IPv4 on**: IP **192.168.77.100**, subnet prefix length **24** (mask 255.255.255.0), gateway **192.168.77.1**, preferred DNS **1.1.1.1** → Save.
9. **Check the path:** `tracert -d -h 3 1.1.1.1` → **hop 1 must be 192.168.77.1**. Then `ping -n 4 1.1.1.1` should get replies. Paste both outputs into `results/20261213/real_home_quick/checks.txt` (or tell the VM operator).
10. **Run:** `cd C:\laglens; powershell -ExecutionPolicy Bypass -File quick_run.ps1`. At each VM cue **"RUN k · ARM · PRESS ENTER ON LAPTOP NOW"**, press Enter **on the VM and the laptop at the same moment** (10 s idle → 30 s download → stop → DONE). Repeat for every run.
- Optional call clip: Google Meet between the Galaxy Book and the iPhone **on mobile data**. Record the Galaxy Book with **Win + Alt + R** (Xbox Game Bar).

## 4. Run sheet: what happens where, and what can run at the same time
**Times are targets. NO-GO at 20:25 (hard).**

### Block 1 (now → about 20:00): all in parallel
| Device | Do |
|---|---|
| **Kiro (Mac)** | Finish agents 1, 2 and 4 (orchestrator, laptop script, local config + `docs/15_QUICK_REAL_TEST.md`), then 3, 5, 6 |
| **Mac Terminal 1** | `cd /Users/uma/Documents/LagLens/Tata-Elxsi-TELIPORT-main/laglens-build && git push origin main` · `scp configs/home_pc.local.json uma@192.168.64.6:/home/uma/Laglens/configs/` · `caffeinate -dimsu &`. Mac Wi-Fi → **Jio**. Unplug the monitor RJ45 from Airtel |
| **Cables** | Belkin → Airtel LAN1 · Honeywell RJ45 → DA310u RJ45 (Galaxy Book) · nothing else on Airtel |
| **UTM** | USB menu: **Belkin and Honeywell attached to the VM** (not macOS). Never attach the monitor's own LAN |
| **VM** (Mac Terminal 2: `ssh uma@192.168.64.6`) | **Install first, while the VM still has its normal internet:** `cd /home/uma/Laglens && git pull --ff-only` · `sudo apt install -y jq tmux dnsmasq` · `ls configs/home_pc.local.json && which jq tmux dnsmasq` · `ip -br link \| grep enx` (both adapters present) · **then** network prep (§5) |
| **Galaxy Book** | §3 steps 1–7 |
| **iPhone** | On a tripod; frame the Mac, monitor, adapters, Airtel router and Galaxy Book |

### Block 2 (about 20:05 → 20:25): in order
1. **VM:** gateway up (§5, command G).
2. **Galaxy Book:** §3 steps 8–9.
3. **VM:** the checks (§5, command H).
4. **Decision by 20:25:** hop 1 = 192.168.77.1 **and** ping works **and** `ip route get` says `dev enxa0cec8fddf40` → **GO**. Otherwise → **NO-GO** (§7, B1).
   - If gateway up fails on dnsmasq/port 53: **don't debug**; set a static IP on the laptop (§3 step 8, B2) and continue.

### Block 3 (about 20:25 → 20:55): runs + recording, in parallel
| Device | Do |
|---|---|
| **Mac** | `ssh -L 8080:127.0.0.1:8080 uma@192.168.64.6` (keep it open) → browser **http://127.0.0.1:8080**. **Cmd+Shift+5** → record the entire screen: dashboard left, VM terminal right |
| **iPhone** | Record a 10–15 s wide shot at the start, and a short close-up of the Galaxy Book during a run |
| **VM** | **Dry run:** `sudo WAN_IF=enxa0cec8fddf40 LAN_IF=enx00e04c661dc2 CONFIG=configs/home_pc.local.json ARMS="none laglens" N=2 lab/real_quick_orchestrator.sh --dry-run` → then `tmux new -s run` → **real run:** the same command without `--dry-run`. It runs **none, laglens, none, laglens**. The **dashboard is only up during laglens runs**. In **laglens run 2**, press **Boost** for the laptop's IP on the dashboard and keep the countdown + Lag Report in shot |
| **Galaxy Book** | `cd C:\laglens; powershell -ExecutionPolicy Bypass -File quick_run.ps1` → press Enter **together with the VM** on each cue |

### Block 4 (about 20:55 → 21:10): in parallel
| Device | Do |
|---|---|
| **VM** | `python3 -m analysis.summarize_real_quick results/20261213/real_home_quick` (**use this `-m` form**, not the `analysis/...py` form in docs/15) → `cat results/20261213/real_home_quick/REPORT.md` → undo (docs/15 undo section / §5 command U) → `git add results/20261213/real_home_quick && git commit -m "Real-home quick test" && git push` |
| **Mac** | Stop the screen recording · `git pull` · **paste REPORT.md to Kiro** → Kiro fills slide 7 (REAL_QUICK) + narration variant B **only from summary.json**, rebuilds the deck |
| **Galaxy Book** | Wi-Fi back on, Ethernet unplugged (back to normal) |
| **Cables** | Monitor RJ45 back to Airtel if needed |

### Block 5 (about 21:10 → 23:00): finishing (each step about 15 min later than shown; trim the edit if needed)
| Time | Device | Do |
|---|---|---|
| 20:55–21:05 | Mac (Keynote/PowerPoint) | **After Kiro rebuilds slide 7:** open `deck/LagLens_Round2.pptx` → check slides 4, 5, 6, 8, 10 for overflow → **export `deck/LagLens_Round2.pdf`** → `ls -lh deck/LagLens_Round2.pdf` (**≤ 9.5 MB**) → re-render the slide PNGs: `swift deck/tools/render_slides.swift deck/LagLens_Round2.pdf video/assets 1,2,3,4,6,8,10` |
| 21:05–21:20 | VM + Mac | Lab clips still missing (per RECORDING_CHECKLIST): rollback/safe mode, probe level + "airtime not available → advise", S2 drop (or dashboard **replay**: `python -m laglens.ui.server --replay <decisions.jsonl>`). The lab testbed and the real gateway **never run at the same time** |
| 21:20–21:40 | Mac | **Narration** from `video/TELEPROMPTER.md` (quiet room, mic close), segment by segment |
| 21:40–22:30 | Mac (CapCut) | **Edit** per `video/EDIT_GUIDE.md`: about 2:40, demo-led, slide images between clips, corner labels EMULATED / REAL HOME, captions (`captions.srt`). In the Block 3 recording keep about 20 s of a none run + about 20 s of a laglens run |
| 22:30–22:45 | Mac | Export **1080p 30 fps, "Lower" bitrate** → check **≤ 45 MB and ≤ 3:00**. Watch once muted, once with sound |
| 22:45–22:55 | Mac | Final checks (`SUBMISSION_CHECKLIST.md`): numbers = REPORT; labels; roll numbers; slide 10 repo link; secrets scan; `git push`; make the repo readable for judges (public after the secrets check, or "available on request" on slide 10) |
| **22:55–23:05** | Browser | Portal → Case Study 3 → upload the **PDF** → upload the **MP4** → **Submit** → screenshot |

## 5. VM commands (one line each; **docs/15_QUICK_REAL_TEST.md is the final runbook**: follow it line by line; these are the same steps)
- **Before prep (while the VM still has normal internet):** `cd /home/uma/Laglens && git pull --ff-only` · `sudo apt install -y jq tmux dnsmasq` · from the Mac: `scp configs/home_pc.local.json uma@192.168.64.6:/home/uma/Laglens/configs/`
- **Prep A:** `sudo nmcli dev set enx00e04c661dc2 managed no`
- **Prep B:** `C="$(nmcli -g GENERAL.CONNECTION dev show enxa0cec8fddf40)"; echo "$C"`
- **Prep C:** `sudo nmcli con mod "$C" ipv4.route-metric 50 ipv6.method disabled && sudo nmcli dev reapply enxa0cec8fddf40`
- **Prep D:** `ip route | grep default` → the first line must be `default via 192.168.1.1 dev enxa0cec8fddf40 … metric 50`
- **G (gateway up):** `sudo LAN_IF=enx00e04c661dc2 WAN_IF=enxa0cec8fddf40 LAN_ADDR=192.168.77.1/24 DHCP_START=192.168.77.100 DHCP_END=192.168.77.200 deploy/pc_gateway_setup.sh up`
- **H (checks):** `ip route get 1.1.1.1 from 192.168.77.100 iif enx00e04c661dc2` → must say `dev enxa0cec8fddf40`. During a download: `tc -s qdisc show dev ifb-wan0` (the Sent count rises; only after laglens/static has created it) or `cat /sys/class/net/enxa0cec8fddf40/statistics/rx_bytes` twice (it rises fast).
- **Run:** `sudo WAN_IF=enxa0cec8fddf40 LAN_IF=enx00e04c661dc2 CONFIG=configs/home_pc.local.json ARMS="none laglens" N=2 lab/real_quick_orchestrator.sh` (first with `--dry-run`; the real run inside `tmux new -s run`)
- **Summary:** `python3 -m analysis.summarize_real_quick results/20261213/real_home_quick`
- **Mac dashboard tunnel (Terminal 3):** `ssh -L 8080:127.0.0.1:8080 uma@192.168.64.6` → http://127.0.0.1:8080 (laglens runs only)
- **U (undo, after the test):**
  - `sudo deploy/pc_gateway_setup.sh down`
  - `sudo deploy/reset.sh`
  - `sudo nmcli dev set enx00e04c661dc2 managed yes`
  - `sudo nmcli con mod "$C" ipv4.route-metric -1 ipv6.method auto && sudo nmcli dev reapply enxa0cec8fddf40`

## 6. Video plan (≤ 3:00, target about 2:40; demo-led, slides in between)
| Segment | Seconds | Content |
|---|---|---|
| Hook | 10 | Real call/latency clip (none arm) or the lab dashboard spike, labelled |
| Problem | 15 | Slide 2 |
| Solution | 15 | Slide 3 (the loop) |
| Architecture | 10 | Slide 4 |
| S1 demo | 25 | none → laglens on the dashboard (REAL HOME clip if GO, else the lab), the Lag Report sentence |
| S2 demo | 15 | Lab: 100→20 Mbps drop, LagLens settles in 2.0 s (EMULATED) |
| Feature montage | 30 | M1 verdict + Lag Report · M2 boost countdown · M3 class correction with confidence · M4 rollback/safe mode · M5 reset (an "NO_TRACE_OK" caption only after the empty tc/nft output is visible; the code doesn't print it) · M6 probe level + "airtime not available → advise" |
| Results | 20 | Slides 6 + 8 (+ the REAL HOME row if any), with the honest lines |
| Production + limits | 15 | Slide 10: the ISP pushes it to RDK-B/prplOS gateways over TR-369; limits; Planned vs Done |
| End | 5 | Team + "Thank you" |

The **"Planned vs Done"** table (deck, slide 7 or 9):
- **Planned:** the full gated real-home test (docs/14: two laptops + phone via the TP-Link, S1 + S3-lite, N=3).
- **Done tonight:** a quick S1, one wired laptop, none vs laglens, N=2, manual procedure (or "not completed" if NO-GO).
- **Next:** the full gated test, Wi-Fi airtime with an mt76 AP.

## 7. Backup plans
| # | If… | Then |
|---|---|---|
| **B0** | The orchestrator fails on the real run (not just a typo) | Manual run. VM: `ping -i 0.1 -w 40 1.1.1.1 > ~/none_run1.txt`, with the Galaxy Book starting 4 downloads by hand: `1..4 \| % { Start-Process curl.exe -ArgumentList '-s','-o','NUL','https://speed.cloudflare.com/__down?bytes=300000000' }`. laglens arm: start the daemon with the local config, same ping. Summarise later (Kiro) |
| **B1** | **NO-GO at 20:25** (no address, hop 1 wrong, adapters dropping, any step failing twice) | Undo (§5 U). Deck/narration use the **lab-only** version + "Planned vs Done: real test not completed tonight". Go straight to Block 5 |
| **B2** | dnsmasq fails (e.g. a port 53 clash with systemd-resolved) / the laptop gets no IP | Static IP on the laptop (§3 step 8) |
| **B3** | An adapter disappears from the VM | UTM USB menu → re-attach; `ip -br link`. Discard that run. A second drop → NO-GO |
| **B4** | The dashboard tunnel fails | Record the VM terminal only, and use the dashboard **replay** for the clips (`--replay <decisions.jsonl>`) |
| **B5** | The none arm shows little bufferbloat (added p95 < 50 ms) | Report honestly: "this line shows little bufferbloat under this load"; no improvement claim |
| **B6** | PDF > 10 MB | Export with lower image quality (Keynote: Image Quality "Good"/"Better"), or File → Reduce File Size, then export again |
| **B7** | Video > 50 MB | Re-export at 720p, or HandBrake "Fast 1080p30" with video bitrate 1800 kbps |
| **B8** | CapCut trouble | Keynote/PowerPoint: put the clips on slides → Record Slideshow with narration → export the movie |
| **B9** | Behind schedule | Cut in order: extra runs → captions (keep 3–4 text boxes) → S2 segment → architecture segment. **Never cut the labels or the limitations** |
| **B11** | `reset.sh` complains about jq | `sudo apt install -y jq` (while the VM still has internet), or follow the undo lines by hand |
| **B10** | Portal upload slow or failing | Start uploading by 23:00 at the latest; try another browser; Mac on a phone hotspot if the Jio Wi-Fi is slow; screenshot any error |

## 8. Starter prompt for the new chat
```
I'm Uma (Team Freaks, TELIPORT S4 Case Study 3, project LagLens). The deadline is TONIGHT 23:59 IST; we upload by 23:00.
Read the attached RESUME_FINAL_NIGHT.md fully. Then:
1) Give me the Samsung Galaxy Book setup steps (§3) one at a time, waiting for my "done" after each.
2) Then guide me through the run sheet (§4) block by block, telling me which device to use and what can run at the
   same time, and checking each output I paste (VM commands are one line each).
3) If anything fails, use the backup plans (§7) and keep us on time (NO-GO at 20:25, upload by 23:00).
Never invent results; every number needs its label (EMULATED / REAL HOME) and N.
```
