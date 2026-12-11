---
description: "Tracker verbs: 'queue up', plan check, plan approve, decision add/rule/list, ticket id next/new/plan/rule/archive/migrate/outcome/record, tracker tag add/generate/check, queue check/ready/hold/lift/report/sync-tags, index check/generate/convert, delegate-phase, phase check, phase merged, and the tracker provider verbs."
paths:
  - 'docs/plans/**'
  - 'docs/proposals/**'
  - 'docs/bugs/**'
  - 'docs/tech-debt/**'
  - 'docs/index.md'
  - 'docs/tracker.json'
---

# Tracker verbs

The shared tracker skills' verbs for plan, queue and ticket work. Each bullet points at its
skill, which holds the detail. The standing rules the verbs serve stay in the
[planning rules](planning.md). Scripts run from `~/.agents/skills/<skill>/scripts/`; "the
operator" is the site's owner.

<a id="plans"></a>

## Plans

- **Readiness:** `plan check <id>` (the `plan-check` skill) lists what stops a plan running: a
  🔒 phase, an unrun Phase 0, open decisions, `TBD`/`TODO` in Build or Acceptance, an open
  question or a blocker in the queue Notes, the guess cap. Run it before queueing a plan, and
  tell the operator what it found.
- **Approval:** "queue up <id> …" from the operator is the approval. Record it with
  `plan approve <id> --via "<their words>" --phases <list|all>`; ⛔ never approve on your own
  judgment, and never ask the operator to say "I approve". An approval also covers merging each
  approved phase's finished work into the integration branch.
- **Decisions:** every question the operator owes on a plan is a `## Decisions` entry, made
  and ruled with the `decision` skill, which also says when to continue on a guess and when to
  pause. ⛔ Only the operator rules.

<a id="tickets"></a>

## Queue and tickets

- **Filing:** `ticket new bug|debt|proposal <slug> "<title>"` (the `ticket` skill) files a ticket
  in one change: the file, its index entry, a queue row with a blank sprint and the bumped next
  free id. Then fill in its body. ⛔ Never file a bug as tech debt, and never guess its sprint.
- **Ids:** take a new queue id or `idx-` number from `ticket id next`, never by hand: it reads
  the integration branch, every unmerged branch and every worktree.
- **A ticket's plan:** the planning session repoints the ticket's row to its plan with
  `ticket plan <id> <plan>`: the id then belongs to the plan's work, the queue keeps one row
  for it, and the ticket stays as the requirements doc. Planning may update the ticket's tags,
  then runs `queue sync-tags`, which copies them to the plan's row. The plan's last phase sets
  the ticket's `status: fixed` (or `abandoned`) in its closeout, then runs `index generate`.
- **Check the queue** after editing it: `queue check` (the `queue` skill) checks the columns,
  the Notes cap, the ticket Tags, planned tickets, each plan's **Status:** line against its
  completion logs, `Next: Phase`, 🔒 rows and their `Open:` ids, duplicate ids, the
  provisionally-done rows, the Status legend and a half-made hold. Fix
  what it finds in the queue or the plan, never in the config.
- **Tags** are never copied by hand: `queue sync-tags` writes each ticket's tags in order and
  copies them to its row, a plan row included (**A ticket's plan:**).
- **What can run:** `queue ready` lists what can run now, and why the rest can't; `--director`
  keeps only approved phases and approved bug runs. It skips a held row (`✋ on hold`), with the
  operator's words. Of the Notes it reads only `Blocked: …` and a question (`Open: …`): a finding
  on the row, which `checks.plan: strict` skips and soft only lists. Read the Notes yourself for
  anything else, and run `plan check` on a row with no plan. It only reports: core's **Sprint**
  rule says who places a row, and its **Status** rule who holds one.
- **What the operator owes:** `queue report --decisions` lists the `## Decisions` entries, and the
  questions no entry holds: an open row's `Open: …`, and a ticket at `gate: needs-decision`. A
  question written any other way isn't in it.
- **Ruling:** apply the operator's ruling on a ticket with
  `ticket rule <id> debt|correct|wontfix|reopen --via "<their words>"` (the `ticket` skill). It
  moves or closes the ticket, adds the dated ruling, retitles it (not on `wontfix`), moves or marks
  its index entry and updates its queue row and inbound links, in one change. `reopen` reverses a
  ruling the same way.
- **Archiving:** `ticket archive <id>…`, or `--closed` for every ✅ and ⛔ row, does the
  four-part archive in one change. A row with outstanding work refuses: give the work its own
  row first, then pass `--outstanding-in <id>`. A provisionally-done row refuses until its
  provisional decisions are ruled. A plan row's planned ticket archives with its plan, once it
  is closed. `--closed` leaves a row whose Item is under `history` or `archive.keep`, with the
  reason. Then fix by hand each path its notes list as text: only links are repointed.
- **Tags:** this repo has no Tags vocabulary yet (`tags` is unset in `docs/tracker.json`). ⛔ Ask
  the operator before adding one; each value is then recorded with
  `tracker tag add <field|tag> <value> "<description>" --approved "<their words>"`.
