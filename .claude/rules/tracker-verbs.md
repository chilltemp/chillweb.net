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
- **Tags:** this repo has no Tags vocabulary yet (`tags` is unset in `docs/tracker.json`). ⛔ Ask
  the operator before adding one; each value is then recorded with
  `tracker tag add <field|tag> <value> "<description>" --approved "<their words>"`.
