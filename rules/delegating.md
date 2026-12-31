# Handing work over, and fresh eyes

Part of level 1, `how-i-build.md` (one folder up): read it before a sub-agent builds or reviews. Who does what: `how-i-build.md` §1b. A § number means a section of `how-i-build.md`.

- **The brief carries everything:** the sub-agent starts from zero and sees no chat, so give it the goal, files,
  steps, rules to follow (`how-i-build.md`, the L2 file, the app's CLAUDE.md) and the checks that prove it works.
- **Fresh eyes on the plan, before the build** (from Google's elephant-goldfish-model, 27/12/2026): for work that goes to Sonnet
  and for high stakes, a reviewer sub-agent that never saw the chat reads the brief and the code, and changes nothing. First it says in its own
  words what will be built and how the app works today: if that is wrong, the brief is unclear. Then it lists every decision the
  brief leaves to the builder, and what already exists in the code. Opus repairs the brief; a choice that is Tõnis's goes to him.
  One round, no report file. Small, clear changes skip it.
- **Several builders at the same time** (30/12/2026, STM 1.158: four parts in one session): each one gets a work copy of its own (`git worktree`) and its own
  files, named in the brief. Versions, changelogs and todo lists belong to the lead alone. The lead brings the parts in one at a time and runs the tests after each,
  **only after the builder's final report** (31/12/2026, STM 1.161.0: merged while the builder still worked, its last commit was missing, and the fault went out). Before the push: `git log main..<branch>` is empty.
- **Review before delivery:** read the diff, run the tests again, fix or send back. Opus owns the result.
- **Fresh eyes for high stakes** (from ECC's santa-method, 20/12/2026): engineering calculation logic and anything
  that changes a Tekla model also get a reviewer sub-agent that never saw the plan. It gets only the rubric (the L2
  rules, e.g. STANDARD.md §0 or the Tekla safety list), the diff and the tests, and reports findings; Opus decides.
  One reviewer is enough. If the fixes change the calculation or the model edits again, the same reviewer looks once more
  at the fixes (learned on STM, 23/12/2026: the second look found two more faults).
- **Every finding brings its evidence** (from elephant-goldfish-model, 27/12/2026), from any reviewer: the file and line, what goes wrong for whom
  (§1, a fault somebody can meet), and **Blocker** (don't build or deliver), **Major** (fix now) or **Nit** (only if cheap). No
  evidence: "not confirmed", and Opus checks it before acting on it.
