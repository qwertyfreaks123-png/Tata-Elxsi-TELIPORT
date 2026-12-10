# 06 · Deliverables checklist (brief → where → status)

Tick `[x]` when done. Fill in the path. Turn 6 makes sure no row is blank.

## Expected output and acceptance evidence (brief)

| ✓ | Brief item | Where it lives | Turn |
|---|---|---|---|
| [ ] | Traffic-class and link-capacity estimator | `laglens/classifier.py`, `laglens/estimator.py`, `results/ml/report.md`, S2 table | 2, 4, 5 |
| [ ] | Dynamic QoS policy engine and enforcement module | `laglens/policy.py`, `laglens/enforcer.py`, `laglens/verify.py` | 3 |
| [ ] | Dashboard: latency, jitter, loss, throughput, queue depth, fairness | `laglens/ui/`, screenshot on slide 9 | 4, 5 |
| [ ] | Automated baseline-versus-optimized experiments | `lab/run_matrix.sh`, `results/<date>/REPORT.md` | 3, 5 |
| [ ] | API or UI for temporary service intent | `POST /api/intent/boost` + dashboard form | 4 |
| [ ] | Architecture diagram (device, edge, network, data, analytics, UI) | slide 4, `docs/architecture.png` | 6 |
| [ ] | Setup guide: prerequisites, exact versions, commands, configuration, verification | `SETUP.md` | 6 |
| [ ] | Scripted demo: reset → condition → collect evidence → result report | `lab/demo.sh` | 3, 5 |
| [ ] | Known-limitations section (hardware, certification, scale, proprietary integration) | `00_SOLUTION.md` §8, slide 10, `REPORT.md` | 6 |

## Constraints (brief)

| ✓ | Constraint | Evidence |
|---|---|---|
| [ ] | No decryption | Classifier feature list (`docs/02` §5.6); nDPI offline only |
| [ ] | Linux tc / open enforcement | `enforcer.py` recipes (`docs/02` §6) |
| [ ] | IPv4 + IPv6 | nft `inet` table with v6 sets; lab dual-stack; one IPv6 run in REPORT |
| [ ] | Rollback + no starvation | `verify.py`, safe mode, CAKE tin floors, bulk guard; S3 starvation check |
| [ ] | Classifier confidence + correction | `classify` events with confidence; `/api/intent/correct` |
| [ ] | Third-party licences documented | `LICENSES.md` |
| [ ] | Generated data + impairment settings included | `manifest.txt` per run, `ml/data` generator scripts, configs |
| [ ] | Emulation labelled + model and limits explained | `REPORT.md` labels; `SETUP.md` "Emulation model" section |
| [ ] | No secrets in git; example secrets fictitious | `.gitignore` (`*.local.json`), `git grep` check in Turn 8 |
| [ ] | Bounded, observable, reversible; failure → safe state | TTLs, decision log, `--reset`, safe mode, systemd `ExecStopPost` |

## Round-2 submission

| ✓ | Item |
|---|---|
| [ ] | 10-slide PPT (+ PDF) |
| [ ] | 3-minute video |
| [ ] | Repo link / prototype evidence |
| [ ] | Submitted on the portal before 13 Dec 23:59 IST (target 18:00) + confirmation screenshot |
