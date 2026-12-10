# Start-of-turn prompt

Open Claude Code **inside `laglens-build/`** (after `git pull`) and paste this, filling in the two blanks:

---

I am **<Uma | Kesav>** from Team Freaks, and this is **Turn <N>** of our LagLens build (TELIPORT S4, Case Study 3, Round 2; deadline 13 Dec 2026, 23:59 IST).

Before doing anything, read these files in order:
1. `CLAUDE.md` (rules: honesty, brief constraints, code style)
2. `README.md`
3. `HANDOFF.md` (what the previous turn left; newest entry first)
4. `docs/00_SOLUTION.md`
5. `docs/02_MODULES_AND_INTERFACES.md`
6. `docs/03_BUILD_PLAN.md` → section "Turn <N>"
7. Any other doc that Turn <N> points to (`01` setup, `04` test plan, `05` deck/video).

Then:
- Summarise in 5 lines what Turn <N> must deliver and its acceptance checks, and list anything in HANDOFF that blocks it.
- Do the steps **in order**. After each module, write and run its tests (`python -m unittest discover -s tests`).
- Follow the contracts in `docs/02` exactly. If something must change, change `docs/02` in the same commit and tell me.
- Anything needing root or hardware: give me the exact commands to run, then wait for my output before continuing.
- Never invent measurements. Results come only from files in `results/`, labelled EMULATED or REAL HOME with N.
- At the end:
  1. run all tests;
  2. update `HANDOFF.md` using its template;
  3. tick finished rows in `docs/06_DELIVERABLES_CHECKLIST.md`;
  4. commit with message `Turn <N>: <summary>`;
  5. push;
  6. `git tag turn-<N>-done && git push --tags`.

---

**Tips**
- If the session runs long, ask the AI to update `HANDOFF.md` early ("checkpoint"), so nothing is lost.
- Keep the AI focused on this turn's list. Stretch items (☆) only if everything else passes.
