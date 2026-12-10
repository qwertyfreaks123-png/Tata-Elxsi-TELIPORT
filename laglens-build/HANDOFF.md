# HANDOFF log

Update this at the **end of every turn**. The next person (and their AI session) reads it first. The newest entry goes on top.

---

## Template (copy for each turn)

```
## Turn N — <name> — <date, time IST>
**Done**
- …
**Not done / blocked**
- …
**How to run what exists**
- …
**Results produced (path, label EMULATED/REAL HOME, N runs)**
- …
**Known issues / risks**
- …
**Next turn: first step**
- …
```

---

## Turn 0 — planning (prepared before the build)
**Done**
- Solution agreed (`docs/00_SOLUTION.md`).
- Build plan, module specs, test plan, deck/video plan, deliverables checklist written.
- Fixtures (synthetic) and configs added.
- Existing lab testbed (`lab/testbed.sh`) and `tools/split_rtt.py` copied in. The testbed's plumbing was checked in a container without `sch_cake`; its **CAKE arm has never run yet**.

**Not done**
- No LagLens code yet.
- No measured numbers yet.
- Wi-Fi device not yet borrowed (see `docs/reference/borrow_list.md`).

**Next turn: first step**
- Turn 1 (Uma): follow `docs/01_SETUP_PC_AND_HARDWARE.md` §1–§3 on the PC.
