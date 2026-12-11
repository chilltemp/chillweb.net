---
description: "Use when a prompt names a CW-<n> id or says 'queue up', when authoring or working a plan (docs/plans/), when reading or editing the queue, when filing, ruling, archiving or working a ticket (docs/proposals/, docs/bugs/, docs/tech-debt/), or when editing docs/tracker.json."
paths:
  - 'docs/plans/**'
  - 'docs/proposals/**'
  - 'docs/bugs/**'
  - 'docs/tech-debt/**'
  - 'docs/index.md'
  - 'docs/tracker.json'
---

# Planning rules

- Start with the project-wide rules in [AGENTS.md](../../AGENTS.md).
- This file governs plans, the implementation queue
  ([docs/proposals/_implementation-order.md](../../docs/proposals/_implementation-order.md)) and
  tickets.
- **The tracker:** the shared tracker skills do this file's queue, plan and ticket steps, configured in `docs/tracker.json`; each verb's bullet is in [tracker-verbs.md](tracker-verbs.md).

## From proposal to plan

- A queue row's Item links to the doc that owns the task: a proposal, a plan or a ticket. A planning
  session turns **one** task into a plan at `docs/plans/<topic>-plan.md`; the proposal stays as the
  requirements doc, and the plan links to it.
- **Filing, ids, tags and a ticket's plan:** `ticket new`, `ticket id next`, `tracker tag add` and `ticket plan` (the `ticket` skill), as [tracker-verbs.md](tracker-verbs.md#tickets) says.
- ⛔ **One task per planning session.** No plan while an open question would change its shape:
  resolve it with the owner first.
- A small task the owner marks "single session" may be worked without a plan; its notes go in the
  proposal under `## Outcome`, and the closeout sets its frontmatter `status: fixed` (or
  `abandoned`).

## Plan structure

- Plans with **2 or more phases**. Each phase is **one working session**, self-contained.
- The first line after the `#` title is the status line (see [Status Legend](#status-legend)). The
  owner's approval goes in YAML frontmatter before the title, written only by `plan approve`; a plan
  with no approval has no frontmatter.
- Every plan embeds a short **How to work this plan** section, so the protocol travels with it.
  Closing a phase means: evidence, the completion log, the status line and the queue row. Merging,
  pushing and removing a worktree or branch are never the worker's steps: the owner does them in
  their own session, or a Director does after `phase check`.
- **Readiness and approval:** `plan check` before a "queue up", and `plan approve` to record one (the `plan-check` skill), as [tracker-verbs.md](tracker-verbs.md#plans) says.
- **Decisions:** a question the owner owes on a plan is a `## Decisions` entry (the `decision` skill), as [tracker-verbs.md](tracker-verbs.md#plans) says.
- **Director runs:** a Director launches, checks and merges approved phases with `delegate-phase`, `phase check` and `phase merged`, as [tracker-verbs.md](tracker-verbs.md#plans) says.
- **The tracker provider:** Atrium reads and writes this tracker through `tracker.sh` (the `tracker` skill), as [tracker-verbs.md](tracker-verbs.md#plans) says.
- **Working a bug:** an approved open bug with no plan is fixed in one bug run (`plan approve`, `delegate-phase`, `ticket outcome`, `ticket record`), as [tracker-verbs.md](tracker-verbs.md#plans) says.

### Phase skeleton

```markdown
## Phase N — <title>
**Goal:** <one line>
**Build:** <steps · file anchors · what changes in the build or the deploy · rollback>
**Acceptance criteria:** <done when…>
**Completion log** — _status: ⬜ not started_
<!-- What landed · the evidence · every decision, deviation and gotcha a later phase consumes -->
```

Once, at the plan's end:

```markdown
## Decisions

<!-- One `### D<n>: <question>` entry per question the owner owes, made with `decision add`
     and ruled with `decision rule` (the `decision` skill). -->
```

- A new plan ends with a `## Decisions` section, never an "Open questions" list.
- **Before a plan names a command that exists now, run it once.** A command for a state that
  doesn't exist yet (a new framework's build) is checked by the Phase 0 spike, or at the start of
  the phase that first runs it.

### Premise spikes

If a phase depends on vendor or framework behaviour nobody here has verified (a framework's
features, a plugin, Vercel's build), the check is a **Phase 0 spike** that runs first, and no
dependent phase starts until it passes.

- An acceptance criterion phrased "verify that X behaves as assumed" is misfiled: it is a
  precondition. Lift it into Phase 0.
- A spike changes nothing that ships: no push, no deploy, no dependency change on `dev` or `main`. Its output
  is its completion log. Give it pass/fail gates, and say in the plan what happens on each.
- Read the vendor's docs or release notes for the **current** version, not model memory.
- A dependent phase may be written before the spike returns, marked on its first line
  `**Provisional:** written from Phase 0's expected outcomes.` Phase 0's closeout confirms or
  rewrites it and removes the marker. ⛔ A phase still marked provisional never starts.

### Working a phase

1. Before: read `AGENTS.md`, this file and the completion logs of all earlier phases (the plan is the
   intent; the logs are the reality). Set the phase to 🟡 in the status line and its completion log.
2. Before ending: prove the acceptance criteria with evidence (command output, a local build, a
   screenshot), write the completion log, set the status line, and update the queue row (Status and
   Notes only). If the plan text was wrong, fix the plan.
3. Nothing reaches Vercel from a phase unless the plan's phase says so and the owner approved it.

## The Implementation Queue

`docs/proposals/_implementation-order.md` is the to-do list: **one table, one row per task, no
history.** It answers _what do I do next_, nothing else. `docs/tracker.json` names its path and
columns.

Columns are exactly `| # | Item | Sprint | Status | Notes |`, plus any the config adds.

⛔ **The table is unaligned on purpose:** one space around each cell and no padding, so a one-row edit
is a one-line diff. Never align it, and never remove the prettier-ignore comment above it. Run
`queue check` (the `queue` skill) after an edit.

- **Checking the queue, its Tags, what can run, what the operator owes and holds:** `queue check`, `queue sync-tags`, `queue ready`, `queue report`, `queue hold` and `queue lift` (the `queue` skill), as [tracker-verbs.md](tracker-verbs.md#tickets) says.
- **#** — a `CW-<n>` id. ⛔ **Numbers never change, and ids are never reused**, including the
  ids of rows archived out of the table. A new task takes the next free id, recorded in the queue's
  own header (`**Next free id: CW-<n>.**`); bump it when you add a row. Rows are re-ordered
  freely and never renumbered.
- **Item** — the task, as a link to the doc that owns it (a proposal, a plan, a ticket or a
  handoff). ⛔ Never phases, never a description.
- **Sprint** — one of the values in `queue.sprints`, or blank: filed, not yet placed. ⛔ **Only the
  operator sets or changes a sprint**, blank included.
- **Status** — symbol + word: ⬜ not started · 🟡 partial · ✅ complete · 🤞 provisionally done ·
  ⛔ abandoned · ✋ on hold.
  ⛔ No dates, no detail: it is derived from the linked doc.
  ✋ is the exception: ⛔ **only the operator holds or lifts a row**, and only `queue hold` and
  `queue lift` write it, with the operator's words. ⏸ marks a phase, never a row.
- **Notes** — blockers, the next/remaining phase (`Next: Phase <id>`), and open questions **only**.
  ⛔ **At most `queue.notesCap` characters (100 by default), counted on the raw markdown.** A fact
  that does not fit lives in the linked doc. Never write a negative state. A 🔒 row's Notes list
  its open ids (`Open: D2, D3`); a merge-pending 🔒 asks no ruling and lists none.
- **The table carries no history.** Logs, measurements and decisions belong in the linked doc.
- **Archiving a row is an operator request, never routine housekeeping.** A ✅ or ⛔ row stays until
  the operator asks. Work still outstanding on it gets its own new row first.
- **Ruling and archiving:** apply a ruling with `ticket rule`, and archive rows with `ticket archive` (the `ticket` skill), as [tracker-verbs.md](tracker-verbs.md#tickets) says.
- **The docs index:** its Bugs and Tech Debt sections are generated, and `index check` follows a docs change (the `index` skill), as [tracker-verbs.md](tracker-verbs.md#tickets) says.

⚠️ **A status request is a read, not an audit.** Report what the table says; if the table and
reality disagree, say so.

## Status Legend

A multi-phase plan's first line after its title is its status line, every phase in order:

```markdown
**Status:** Phase 0 ✅ · Phase 1 🟡 · Phase 2 ⬜
```

⬜ not started · 🟡 in progress · ⏸ paused · 🔒 blocked on an operator ruling (or merge pending:
finished before the lock, every entry on it ruled, waiting only on its merge) · ✅ done · ⚠️ done
with caveats · 🤞 provisionally done (finished; a provisional decision awaits a ruling — counts as
finished, and the row can't archive until it is ruled)

- 🟡 = an agent is working the phase now. ⏸ = stopped part-way; ⛔ **at most one ⏸ per plan.**
- 🔒 = waits on an operator ruling; never launched until the ruling lands. The `decision` verbs set
  and lift 🔒 and 🤞: ⛔ never by hand.
- Each phase heading is `## Phase <id> — <title>`, and the phase ends with
  `**Completion log** — _status: <mark> <word>_`, which moves with the status line and the queue row.
- An optional `**Log:**` line after the status line names, as a code span, a file that holds the
  full completion logs when they live outside the plan.

## Bugs and tech debt

Sort every finding from testing, review or daily work with one test: **may a test assert today's
behaviour as correct?** No → bug.

- **Bug** → `docs/bugs/`: wrong today against a spec, a rule, an operator decision, a contract or a
  reasonable user's expectation, with a reproduction.
- **Tech debt** → `docs/tech-debt/`: the behaviour is right but how it is built costs later, or the
  operator ruled a bug never or unplanned.
- **Proposal** → `docs/proposals/`: a feature that was never built.
- **No ticket:** the behaviour matches the spec.

| Finding | Type |
| ------- | ---- |
| Wrong result for a real input, even if no caller reaches it yet | Bug |
| Breaks only under a future design | Tech debt |
| Fails an accessibility standard | Bug |
| Flaky test: red on correct code | Bug |
| Missing test coverage | Tech debt |
| Vendor fault with no fix available in this repo | Tech debt |
| A protection that exists but fails | Bug |
| A protection never built | Tech debt |

- ⛔ **Filing never authorizes a fix.** A filed ticket waits for the operator.
- ⛔ **Only the operator turns a bug into tech debt**, by ruling it never or unplanned, and only the
  operator rules a report correct. A bug with a plan to fix it stays a bug, in any sprint.
- ⛔ **Only the operator places a ticket in a sprint.** A new ticket's queue row has a blank sprint.
- **Ticket fields** are frontmatter, which the `ticket` verbs write, as [tracker-verbs.md](tracker-verbs.md#tickets) says.

"The operator" in this file is the site's owner.
