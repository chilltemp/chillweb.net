---
id: CW-2
type: proposal
status: open
description: "**CW-2.** Read before turning the 2026-12-10 talk into a site page, or touching the presentations/ folder"
---

# Proposal: Write up the 2026-12-10 talk "Teaching the agents" as a page on the site

**Filed:** 2026-12-10, on the owner's request that day: "The presentations folder has a
presentation I did today that I'll want to convert into a writeup on the site, once the new site
is ready." **Blocked on [CW-1](../plans/astro-starlight-migration-plan.md)**, the move to Astro +
Starlight: the page is written for the new site, not for Nextra.

## Problem

On 2026-12-10 the owner gave a 30-minute talk, "Teaching the agents: repo rules for agentic
coding", about the readingorder.info repo: going from no AI to several agents working in parallel,
and what its rules, tests and plans had to become. The talk exists only as a slide deck and its
evidence; the site has no write-up of it.

⚠️ **The source is not in git.** It is in `presentations/2026-12-10-teaching-the-agents/`, an
**uncommitted, untracked folder in the main checkout** (`~/github/chillweb.net`). It is not on any
branch, so a worktree or a fresh clone doesn't have it: read it from the main checkout's path. It
holds:

- `README.md`: what the folder is, how the deck was presented, how to reproduce the numbers.
- `HANDOFF.md`: the write-up's starting point: the story, every number and how it was measured,
  the corrections, the stories, the decisions made with the owner, and open items (§12, with a
  suggested structure).
- `deck.html` (25 slides, with speaker notes), `speaker-notes.md`, `stats-page.html`, `scripts/`
  and `data/` (the raw numbers).

## Proposal

One writeup page (or a short series) on the new Starlight site, written from `HANDOFF.md` and the
deck, not a copy of the slides:

- Structure as `HANDOFF.md` §12 suggests: the review ladder (every diff → every phase → every plan)
  as the spine, with the rules ladder (lesson → rule → lint → test → hook) and the root rules
  file's evolution as the supporting threads, and the numbers as sidebars.
- Charts and figures as static images or Starlight components, from `data/`; nothing that needs
  Atrium to render.
- ⛔ **Scrub before publishing**, as the folder's README says: `deck.html` hard-codes an absolute
  home path, an Atrium workspace id and an Atrium pane id. None of them, and no other local path or
  id, goes on the public site.
- Whether the folder itself gets committed, and where, is the owner's call (below); until then it
  stays untracked and untouched.

## Open questions

- Where does the page live in the site's sidebar: a new section (talks, or agentic coding), or
  under an existing one?
- Is the deck published too (scrubbed, as a download or an embedded page), or only the write-up?
- Does the `presentations/` folder get committed (scrubbed, perhaps outside the content tree), kept
  local only, or moved to another repo?
- What the owner adds that git can't show (`HANDOFF.md` §12): review hours early on, the correction
  that hurt most, anecdotes from the heavy-review months.
