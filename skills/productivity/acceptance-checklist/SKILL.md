---
name: acceptance-checklist
description: Before any code, turn a change into 5–10 numbered, testable requirements, a not-building list and a declared scope, each requirement mapped to one behaviour check written first. The owner approves it and the check files are frozen by hash. Used by verify-first stage 02, or alone when the user asks for an acceptance checklist.
---

# Acceptance checklist

The checklist is the contract: what gets built, how each item is proven, and what is out. It also caps the tests, so keep it short.

Write `<change>-checklist.md` in the project's notes location, outside the target repo.

Start from the task brief's draft requirements (verify-first Intake), or from requirements the owner states. Each row cites the requirement it comes from. If the requirements aren't understood yet, go back to Intake rather than guessing them here.

## 1. Draft

| ID | Behaviour (one sentence, observable, falsifiable) | Check (behaviour-level test or command) |
|----|----------------------------------------------------|------------------------------------------|
| R1 | ... | ... |
| E1 | edge case ... | ... |

- 5–10 rows. More means the change should be split.
- List edge cases (E rows) from the spec and the owner's answers, before reading the implementation.
- For a matcher, filter or anything that decides by comparing records: list the dimensions it keys on (for example target, actor, time, key, outcome or error code). Each dimension gets an E row with a "different value" case, or goes under Not building. The owner chooses at approval.
- One check per row, at the level a user or caller would notice: an acceptance scenario, an API call, a property test for pure logic. Not a unit test per function.
- Rows that only preserve behaviour (refactors) name the existing check that must stay green.

Add:

- **Not building:** related things that are out of scope.
- **Scope:** the paths or modules the change may touch. Anything outside is out of scope unless the owner adds it.

## 2. Write the checks

Write the checks before the implementation, using the project's test conventions. Run them: each must fail, or not run yet, for the reason its row describes. Record the output in the checklist. Don't write implementation code at this step.

## 3. Approve and freeze

The owner reads, edits and approves the checklist. **No implementation before approval.** Then freeze the checks:

```sh
git hash-object <check files> > <change>-frozen.txt
```

Record the base commit next to the hashes. After this point, changing a row or a check needs the owner's approval and a new freeze. The implementer never edits a frozen check to make it pass. If a check turns out to contradict its requirement, stop and flag it.
