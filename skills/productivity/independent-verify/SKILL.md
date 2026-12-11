---
name: independent-verify
description: After implementation, a fresh session from a different model family proves each approved checklist row from evidence it produces itself. It re-runs everything in a clean worktree, confirms the frozen checks are unchanged, shows each check fails without the change, lists unmapped diff hunks, and writes an evidence table. Used by verify-first stage 04, or alone when the user asks to verify a change against its checklist.
---

# Independent verify

The verifier trusts nothing the implementer says. It produces its own evidence.

## Setup

- Run in a fresh session, from a different model family than the implementer where available (for example Codex when Claude built it). If that isn't possible, say so in the trace. A verifier from the implementer's family doesn't count toward Gate B unless the owner accepts it in the trace.
- Give it the approved checklist, the frozen hashes and base commit, the pinned candidate commit, and the project rules. **Do not** give it the implementer's summary, notes or claimed results.
- Work in a throwaway worktree so the real checkout never changes:

```sh
git worktree add --detach <tmp> <candidate>
```

Write `<change>-trace.md` in the project's notes location. Remove the worktree when done.

## 1. Frozen checks unchanged

Run `git hash-object` on each frozen check file in the worktree and compare it with the frozen hashes. Any mismatch fails the run: report it and stop.

## 2. Green on the candidate

Build if the project needs it, run every row's check, and record the command, exit code and output tail.

## 3. Red without the change

For each row with a new or changed check:

1. In the worktree, put the non-check files back to base: `git checkout <base> -- <changed paths>` for files that exist at base, and delete files the change added (`git diff --name-only --diff-filter=A <base> <candidate>`).
2. Rebuild if needed and run the check. It must **fail**, for the reason the row describes. A failure for another reason, like a compile error in unrelated code, doesn't count.
3. Reset the worktree to the candidate (`git checkout <candidate> -- . && git clean -fd`).

If the verifier runs read-only, the orchestrator prepares a second worktree for this step: the non-check files at base, the frozen checks in place. Instead of steps 1 and 3, the verifier confirms that worktree's commit, its untracked files and the check hashes.

Where the project has a mutation tool for the language, also run it on the changed lines and report surviving mutants. A check that passes without the change, or kills no mutant, proves nothing: mark the row `check does not bind`.

## 4. Unmapped hunks

Go through `git diff <base> <candidate>`. List every hunk that no row covers and every path outside the declared scope.

## Trace file

| ID | Check | Code (file:line) | Green: cmd, exit, tail | Red: cmd, exit, tail | Status |
|----|-------|------------------|------------------------|----------------------|--------|

Status is one of `proven`, `partly proven: <clause not exercised>`, `check does not bind`, `failing`, `not built`, or `n/a: no behaviour change` (refactor rows: green only). Use `partly proven` when the check passes but doesn't reach every clause of the row, for example a mocked step or one-row test data.

Then list:

- Frozen check result
- Unmapped hunks and out-of-scope paths
- Conflicts: any row where the check and the requirement disagree. Flag these to the owner; don't resolve them.
- What could not be verified, and why
- Candidate SHA and verifier model

The verifier reports. It does not edit code, fix findings or publish.
