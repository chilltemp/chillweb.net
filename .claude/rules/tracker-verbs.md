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
- **Director runs:** a Director launches an approved phase with `delegate-phase <id> --repo
  <path>` (the `delegate-phase` skill). Its worker commits on its own `<id>-p<N>` worktree branch
  and never merges; the Director checks the hand-back with `phase check` (the `phase-check`
  skill), then merges it into the integration branch under the approval, one merge at a time,
  and runs `phase merged`. A failed post-merge check → the Director re-runs it once; failing
  again, it reverts the merge and takes it to the operator. A merge conflict goes back to the
  worker. ⛔ A paused phase never merges. This is the Director exception to
  [Commit on `dev`](../../AGENTS.md#commit-to-main).
- **The tracker provider:** Atrium reads and writes this tracker through `tracker.sh`'s
  provider verbs (the `tracker` skill). Its records follow the same rules as the verbs they
  wrap: only the operator rules or approves, and the agent records the operator's own words.
- **Working a bug:** an open bug can be fixed with no plan, as one bug run, once the operator
  queues it ("queue up <id>"): record that with `plan approve <id> --via "<their words>"` and no
  `--phases`. The approval is on the ticket, and covers one run and merging its hand-back into
  the integration branch (`dev`): the whole `<id>-fix` when the run ends `fixed` or changed no code, else only its record
  (the ticket, the queue, the index and the ticket files it filed or touched, on `<id>-record`,
  built by `ticket record`); its code and tests stay on the kept `<id>-fix` for the next run. A
  Director launches it with `delegate-phase <id>` on `<id>-fix`. The run reproduces the bug in a
  failing test, finds the cause, fixes it, and ends with
  `ticket outcome <id> fixed|needs-plan|paused|stopped`: `fixed`; `needs-plan` for a complex fix
  (the findings and a suggested phase shape in `## Investigation`; the operator orders the plan);
  `paused` on a question the operator owes (a `## Decisions` entry in the ticket); `stopped` when
  it can't reproduce, needs evidence only the operator can gather, finds the behaviour correct or
  really tech debt (a `ticket rule` recommended), needs a push or a Vercel change, or depends on
  another row. The record lives in the ticket. Any outcome but `fixed` holds the bug until the
  operator approves it again. ⛔ For bugs only: tech debt and proposals keep their own paths.
  ⛔ Filing never authorizes a fix.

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
- **Ticket fields** are frontmatter: `id`, `type`, `status`, the tag fields, `atr` and
  `description` (the index entry's text). The prose never repeats them. A ruling changes them
  through `ticket rule`; a fix sets `status: fixed` and adds its card to `atr`.
- **The docs index** is bullets: `- <link> · <status> — <description>`, the description about 200
  characters at most, written as when to read the doc. The Bugs and Tech Debt sections are
  generated from ticket frontmatter (`index generate`, the `index` skill): ⛔ never edit them by
  hand. Archived entries go to its `## Archive` section (`archive.index` is unset).
- **After a docs change:** `index check`. After a ticket's frontmatter is edited by hand (a
  plan's last phase closing its planned ticket), `index generate`.
- **Tags:** this repo has no Tags vocabulary yet (`tags` is unset in `docs/tracker.json`). ⛔ Ask
  the operator before adding one; each value is then recorded with
  `tracker tag add <field|tag> <value> "<description>" --approved "<their words>"`.
