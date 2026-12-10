# Rules for AI coding sessions in this folder

You are helping Team Freaks build **LagLens**, an adaptive, intent-aware QoS engine for home broadband (TELIPORT S4, Case Study 3). Before writing code, read:
- `README.md`;
- `HANDOFF.md`;
- `docs/00_SOLUTION.md`;
- `docs/02_MODULES_AND_INTERFACES.md`;
- the current turn in `docs/03_BUILD_PLAN.md`.

## Honesty (most important)

- **Never invent results.** Numbers come only from runs in `results/`.
- Label every result **EMULATED** (lab, network namespaces) or **REAL HOME**, and record N (number of runs), the setup and the date.
- If something can't be tested in this environment (no root, no `sch_cake`, no hardware), say so in `HANDOFF.md`. Don't pretend it works.
- Targets (e.g. "< 30 ms") are targets until measured. Keep the word "target" next to them.

## Brief constraints (must hold in all code)

- **No payload inspection or decryption.** Use only headers, sizes, timing, ports and conntrack counters. DPI tools (nDPI etc.) may be used **offline for labelling only**.
- Enforcement uses **Linux tc (CAKE), nftables, iw, ip rule**.
- **IPv4 and IPv6**: nftables `inet` family; every set and rule has a v6 twin.
- **No starvation:** CAKE tins keep minimum shares; boosts are capped (max 2 at once, TTL ≤ 60 min).
- **Every automated change is bounded, logged, verified and reversible.** On any crash, exit or failed health check → **safe mode** (static CAKE, no dynamic marks).
- Classifier outputs **confidence**; low confidence → **abstain** (best effort); user corrections apply to live flows.
- Each AI component has a **deterministic baseline**, and we report both.
- **No secrets** in git (Wi-Fi passwords, tokens, phone numbers, MAC addresses of real people's devices in committed configs). Example values must be obviously fake.
- Document third-party licences in `LICENSES.md`.

## Code style

- Python ≥ 3.10. Use the **standard library first**. Allowed extras: `lightgbm`, `scikit-learn`, `numpy`, `pandas`, `matplotlib` (ML/analysis only).
- The core daemon must run with the stdlib only (ML model optional).
- Follow the module layout in `docs/02` §1. We work in turns (one person at a time), so any file may be edited, but **the contracts in `laglens/contracts.py` and the config/log formats in `docs/02` are fixed**. If you must change one, update `docs/02` in the same commit and note it in `HANDOFF.md`.
- Every module gets `tests/test_<module>.py` (`python -m unittest`).
- Tests must pass **without root**: use `fixtures/` and `Shell(dry_run=True)`. Root-only checks go in `lab/` scripts.
- All system commands go through `laglens/shell.py` (supports dry-run + command history). No `os.system`.
- Commands that change the system must have a matching undo and be logged to the decision log.
- Keep functions small; write docstrings that state inputs, outputs and failure behaviour.

## End of every turn

1. `python -m unittest discover -s tests` → all green, or explain the failures in HANDOFF.
2. Update `HANDOFF.md` (done / not done / how to run / known issues / next turn's first step).
3. `git add -A && git commit -m "Turn N: …" && git push && git tag turn-N-done && git push --tags`.
