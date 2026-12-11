# Implementation order

The project to-do list: **one row per task, in recommended implementation order.** It answers _what do
I do next_ and nothing else — ⛔ **it carries no history.** Every session log, measurement, decision
and correction lives in the linked doc. The rules for editing this table are in this repo's planning
rules (§The Implementation Queue). ⚠️ **A status request is a read, not an audit.**

**Status:** ⬜ not started · 🟡 partial · ✅ complete · 🤞 provisionally done · ⛔ abandoned · ✋ on hold (⛔ only the operator
holds or lifts a row: `queue hold`, `queue lift`)
**Sprint:** `current` · `next` · `future`, or blank (filed, not yet placed) — ⛔ **only the operator
changes a sprint value**, blank included.
**Id:** `CW-<n>` — a queue row. ⛔ Not a phase, a priority, or a plan part. An id with another
repo's prefix, or one not in this table, means the wrong session: stop and say so, never look for a
near match.
**Notes:** blockers · the next/remaining phase · open questions — ⛔ **100 characters max**, counted
on the raw markdown. A fact that does not fit was never queue content: it lives in the linked doc.
**Next free id: CW-4.** ⛔ Ids are never reused, including the ones whose rows have been
archived out of this table.

⛔ **The table is unaligned on purpose:** one space around each cell and no padding, so a one-row edit
is a one-line diff. Never align it, and never remove the comment above it. Run `queue check` (the
`queue` skill) after an edit.

⛔ **Rows leave this table only when the operator asks.** A ✅/⛔ row stays until then.

<!-- prettier-ignore -->
| # | Item | Sprint | Status | Notes |
| --- | --- | --- | --- | --- |
| CW-1 | [`plans/astro-starlight-migration-plan`](../plans/astro-starlight-migration-plan.md) |  | 🟡 partial | Next: Phase 4. Open: D7 |
| CW-2 | [`proposals/teaching-the-agents-writeup`](teaching-the-agents-writeup.md) |  | ⬜ not started | Blocked: CW-1, the move to Astro + Starlight |
| CW-3 | [`proposals/starlight-theming`](starlight-theming.md) |  | ⬜ not started | Blocked: CW-1, the move to Astro + Starlight |
