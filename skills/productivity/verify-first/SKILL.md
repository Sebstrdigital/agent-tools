---
name: verify-first
description: Run a change through six gated stages where most effort goes to agreeing what gets built and proving it was built, nothing more. Calls acceptance-checklist before code and independent-verify after. The owner stays in charge of decisions and publication. In trial; started by hand, with a retro after each run. Use when the user says "verify-first" or opts into this workflow for a change.
---

# Verify-first

Agents write code cheaply and overbuild. The hard part is agreeing what gets built and proving it was built, nothing more. So spend the effort on stages 02, 04 and 05, not on writing code.

Trust comes from checks the implementer cannot edit or author, run by someone other than the implementer, against a short spec the owner approved.

Run one stage at a time and name it. This file is a procedure, not permission: project rules, tool permissions and approval requirements still apply, and nothing here relaxes them.

- Start at read-only Intake on explicit opt-in. On a resumed task, pin the checkout, confirm what is already approved, and resume at the first unfinished stage or gate.
- Wait for the owner's explicit go-ahead before each gate. A request to plan, an answer to a design question, and approval to implement are different things.
- Keep one task packet outside the target repo, in the project's notes location (ask once if unknown): scope, base and candidate, checklist, evidence, decisions, next action. Use the project's existing backlog; don't create a second one.

## 01 · Intake: agree on the problem

> What outcome does this change need, who decides, and what must stay unchanged?

Inspect the task, its linked docs, the checkout, current behaviour, project rules, callers and overlaps before asking questions.

Run one existing test in the target area on the checkout. If it can't run, get the setup fixed before Gate A, and record in the brief which tree the tests run in.

Before the first question, give a short background: the system involved, what exists already and what the change adds, and the key terms. Check that the owner is following. Then walk through the task with the owner until you both understand it:

- Ask one question at a time, each with your recommended answer. Work through dependent decisions in order.
- For each decision, list the real options, including fixing the root cause outside the current scope, with the cost and risk of each.
- If the code or docs can answer it, look instead of asking.
- If only the client (or another outside party) can answer it, don't guess and don't make the owner guess: put it on the client list.
- Ask only about things that change the scope or outcome.

Write a **task brief** in the task packet:

1. **The task in our own words.** The owner corrects it.
2. **Sources:** the ticket, docs, existing code and client statements the brief relies on.
3. **Draft requirements:** plain language, numbered, each traced to a source. No checks yet.
4. **Non-goals and constraints**, and who decides what.
5. **Open questions**, split into *for the owner* and *for the client*.
6. **Assumptions and domain terms**, with facts kept separate from assumptions.

Client questions go out through the owner. Don't enter 02 while an open question would change a requirement. Stop for approval to enter 02.

## 02 · Plan: agree on what gets built

> Show me one concrete path today, what would change, and what happens when it fails. What am I delegating, and what still needs my decision?

Show the current and proposed paths, who is affected, failure and retry, real options with trade-offs, and exact source references. Diagram first (see Visual artifacts); explain unfamiliar parts before asking for a decision.

Then run **acceptance-checklist**. It produces the numbered requirements, the not-building list, the declared scope, one behaviour check per requirement, and the frozen check hashes.

For money, migrations or release controls, also name the threat and control, the owner, environment prerequisites, and verification for each guard. Never run a state-changing check against a live target without exact authorization.

**Gate A: authorize local implementation.** The owner understands the plan and approves the checklist, scope, design, permitted actions and run limits. Stop if a material decision is still open.

## 03 · Build: only what's on the checklist

> Build only what we agreed.

Pin the checkout, base and scope. One lead; delegate only independent slices with bounded paths. Make the frozen checks pass without editing them. If a check contradicts a requirement, or the requirement can't be met as written, stop and flag it to the owner: never weaken, skip or special-case a check. Run the narrowest checks that exercise the requirements and affected callers. Never present an unrun check as passing.

## 04 · Verify: independent proof

> Show the evidence on the exact candidate, including what could not be verified.

Run **independent-verify** on the pinned candidate. Fix in-scope failures and unmapped hunks (remove them, or add a row with owner approval), then verify again on the new candidate. Agree a cap on rounds; stop for new scope, missing evidence or exceeded limits.

**Gate B: verdict.** **Ready** means every row is `proven` or accepted by the owner, the frozen checks are unchanged, and there are no unmapped hunks. Otherwise **Needs owner** or **Incomplete**, naming the next action.

## 05 · Walkthrough: make the result inspectable

> What actually changed, why, and how do I know it works? Take me to the exact lines when I ask.

Use the evidence table as the spine. Per row: the behaviour, the changed code, the check, and its red and green output. Show planned vs actual, failure paths with changed steps marked, and review findings with dispositions. Name what is unverified, excluded, or a remaining risk. If the candidate changes, re-verify and show the delta.

**Gate C: confirm intent.** The owner asks questions or sends it back. They confirm they understand the result and want to publish. This is not approval for any remote action.

## 06 · Publish: approve exact actions separately

> Which revision goes where, as which account, and what exact action am I approving?

Prepare the PR or release locally: scope, evidence table, limitations, follow-ups. The limitations list, word for word, every row the trace marks `partly proven` or could not verify. Verify the account, target and revision. If the candidate changes, re-verify the delta and return to Gate C. Every external write (push, PR action, review reply) needs its own exact approval under project rules. Verify what actually published. Report review, CI, merge and release as separate states.

**PR review feedback.** For each finding that could change behaviour, scope or risk: show what the reviewer saw at the exact revision, assess the concern separately from the proposed fix, compare fix now / follow up / decline, and recommend. Wait for the owner's decision. A fix gets a new or updated row and goes through 04 again.

## Retro (after each run)

Write `<change>-retro.md` in the notes location:

- Defects that escaped: what reviewers or CI found that the checklist missed
- Rows that were wrong, missing, or added mid-way
- Unmapped hunks caught; checks that went green without the change
- Rough time and tokens spent, and where
- One change to these skills, if any

## Visual artifacts (02 and 05)

- Claude Code: a private Artifact; check the owner can open it. If unavailable or unapproved for the material, agree a local HTML page instead.
- Other agents: one standalone HTML page with no server or external assets.
- Short labels, labelled flows, expandable detail, pinned source and evidence links. No secrets.
