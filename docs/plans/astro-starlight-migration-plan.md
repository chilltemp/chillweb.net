---
id: CW-1
approved:
  date: 2026-12-10
  via: "phase 0 yes"
  phases: "0"
---

# Plan: Move the site from Nextra to Astro + Starlight (CW-1)

**Status:** Phase 0 🟡 · Phase 1 ⬜ · Phase 2 ⬜ · Phase 3 ⬜ · Phase 4 ⬜ · Phase 5 ⬜ · Phase 6 ⬜

Requirements: [the CW-1 proposal](../proposals/astro-starlight-migration.md). Rebuild the site on
Astro + Starlight with every page, image and URL kept, bring every dependency current (the held
majors included, the `zod` pin and `build-search-index.sh` gone), and update all documentation.

## How to work this plan

- One phase per session, in order. Read [AGENTS.md](../../AGENTS.md), the
  [planning rules](../../.claude/rules/planning.md) and every earlier phase's completion log first:
  the plan is the intent, the logs are the reality. Set the phase 🟡 in the status line and its
  completion log when you start.
- **`main` deploys, so the new site is built on one long-lived branch (D1).** Phase 0 is a spike: it
  changes no site file, and its log merges into `main` like any phase. Phases 1–5 replace Nextra in
  place on the branch `cw-1-astro`, which merges into `main` only at the cut-over: Phase 6, the
  owner's own step, after Phase 5's hand-back. Until then the Nextra site on `main` stays the
  deployed one. ⛔ No push and no Vercel change from Phases 0–5; Phase 6 is the owner's.
- **The branch is the integration branch for Phases 1–5.** It is set up once, before Phase 1
  ([The `cw-1-astro` branch](#the-cw-1-astro-branch)): its own `docs/tracker.json` names
  `"integrationBranch": "cw-1-astro"`, so the tracker verbs treat it as `main` for this work.
  - A Director runs `delegate-phase CW-1 --repo <the cw-1-astro worktree>` from that worktree: the
    worker gets its own `cw-1-p<N>` worktree off `cw-1-astro`, and resumes it if it is kept.
  - The hand-back is checked there: `phase check CW-1 --phase <N> --card ATR-<n> --repo <the
    worker's worktree>` compares the worker's branch with `cw-1-astro`. The Director merges it into
    `cw-1-astro` (never into `main`) and runs `phase merged` from the `cw-1-astro` worktree.
  - The next phase starts from `cw-1-astro` as the last phase left it, the same way. The
    `cw-1-astro` worktree is kept until the cut-over has merged.
  - On the branch, the plan and the queue row are the live copies: record approvals of Phases 1–5
    (`plan approve`), rulings and new decisions there. `main`'s copy shows Phase 0's state until the
    cut-over; `delegate-phase` from `main` refuses a phase finished or 🟡 on the branch.
  - `main` may be merged into `cw-1-astro` at any time (`Merge main into cw-1-astro (ATR-<n>)`),
    to bring in docs or tracker changes made there; site files resolve toward the branch.
- **Content freeze:** from the branch's set-up to the cut-over, a page edit on `main` is redone on
  the branch in the same session, or waits.
- Close a phase with evidence (command output, a local build, screenshots), its completion log
  below, the status line and the queue row (Status and Notes only). Merging, pushing and removing a
  worktree or branch are not the worker's steps: the owner does them, or a Director after
  `phase check`.
- Every commit names its Atrium card (`ATR-<n>`). Never skip the pre-commit hook.
- A question the owner owes is a `## Decisions` entry (`decision add`), never a guess left in prose.
  D2 ruled that every current path stays: if keeping one gets complicated, `decision add … paused`
  and hand back, rather than add a redirect. The only redirects are D3's, from `/nextjs/*`.

## Phase 0 — Spike: confirm Starlight and the premises

**Goal:** Prove, before any build, that Starlight is alive and that each feature the site uses
carries over, with pass/fail gates.

**Build:** Read-only against the repo. Scratch only in `.tmp/cw-1-spike/` (a throwaway
`npm create astro -- --template starlight` project there is fine; nothing from it is committed).
Read the current docs and release notes, not model memory. Gates:

- **G1 — Release activity.** Starlight and Astro each published a release in the last 3 months,
  Starlight supports the current Astro major, and its issue tracker shows maintainer activity. Note
  the versions to pin in Phase 1.
- **G2 — Frontmatter.** Map each Nextra key the pages use: `title`, `sidebarTitle` (→
  `sidebar.label`), `asIndexPage` (→ a folder's `index.mdx`), and the one-off `tags` and
  `git_link` on `index.mdx`. Every page needs a `title`: list the ones that only have an `# H1`.
- **G3 — Sidebar.** Starlight's `autogenerate` per folder gives the current sidebar's groups and
  order, or a hand-written `sidebar` config does.
- **G4 — Code blocks.** Expressive Code takes the pages' `filename="…"` meta (else `title="…"`),
  the `/regex/` line marker used in `homepage/` (`/your-domain-here\\.example/`), and a dark theme
  close to the current `dark-plus`.
- **G5 — Search.** Starlight's built-in Pagefind indexes the static build with no extra script, so
  `build-search-index.sh` and the `pagefind` devDependency can go.
- **G6 — Vercel.** A static Astro build deploys on Vercel with no adapter; Vercel Analytics 2 has an
  Astro integration (`@vercel/analytics/astro`) that works in Starlight's head or a component
  override; the Node version Vercel builds with meets Astro's minimum; and a committed `vercel.json`
  with `"framework": "astro"` sets the build for a project whose preset is Next.js (D5: the owner
  switches the preset at cut-over, and no preview deployment checks it first).
- **G7 — Encrypted files.** In place, Astro's `publicDir` is the same `public/`, so the `.enc`
  layout and the `/public/enc/*` ignore rule stay. Confirm that `decrypt-files.sh` (which decrypts
  each `.enc` beside itself and reads `.env.local` from the working directory) runs as the Astro
  `package.json`'s `postinstall`, and that Astro serves the plaintext (logo `/enc/code.svg`, the
  favicons) as Next does.
- **G8 — URLs and links.** Astro's `build.format` and `trailingSlash` settings, and Vercel's, give
  the current paths (`/homepage/common`, no trailing slash). The pages' relative links (`./common`,
  `./img/…`) resolve the same from Starlight's output, or the content move rewrites them. Which of
  Astro's `redirects` config or `vercel.json` `redirects` serves D3's `/nextjs/*` redirects in both
  the local preview and on Vercel.

**On fail:** G1 → stop the plan and take it to the owner (another framework, or stay on Nextra).
G2–G8 → record what differs in the completion log, rewrite the affected phases, and add a
`## Decisions` entry for any choice that is the owner's.

**Acceptance criteria:** each gate marked pass or fail with its evidence (a link to the docs or
release page, or the scratch project's output); the versions for Phase 1 listed; Phases 1–6
confirmed or rewritten.

**Completion log** — _status: 🟡 in progress_

<a id="the-cw-1-astro-branch"></a>

## The `cw-1-astro` branch

Not a phase: the set-up a Director (or the owner) does once, after Phase 0 has merged into `main`
and the owner has approved Phase 1, and before `delegate-phase` launches it.

1. From the main checkout on `main`: `atrium worktree create --branch cw-1-astro`.
2. In that worktree, set `"integrationBranch": "cw-1-astro"` in `docs/tracker.json`, and record
   the approvals of Phases 1–5 there as the owner gives them (`plan approve … --repo <worktree>`).
   Commit, naming the Director's card.
3. Check: `delegate-phase CW-1 --repo <worktree> --dry-run` offers Phase 1, its worker's worktree
   based on `cw-1-astro`; `queue check` and `plan check CW-1` run clean there.

It stays `cw-1-astro` through Phase 5's merge; Phase 6 sets it back to `main` before the cut-over
merge.

## Phase 1 — Build: Starlight replaces Next in place

**Provisional:** written from Phase 0's expected outcomes.

**Goal:** On `cw-1-astro`, the repo root is a Starlight site that builds and previews locally with
the site's chrome in Starlight's default dark theme, before the content moves; then the owner looks
at it (D4).

**Build:**

- Scaffold Astro + Starlight at the repo root at the versions Phase 0 listed, npm as the package
  manager. Remove the Next app and its packages: `next.config.ts`, `src/app/`,
  `src/mdx-components.ts`, `src/interfaces.ts`, `next-env.d.ts`, `build-search-index.sh`; `next`,
  `nextra`, `nextra-theme-docs`, `react`, `react-dom`, `@types/react*`, `eslint-config-next`,
  `pagefind`; the `postbuild` script and the `zod` override. List each removal in the completion
  log. Leave `src/content/<topic>/` where it is: Phase 2 moves it.
- Keep `prepare`, `postinstall` and `encrypt` in `package.json`, `public/enc/`, and the
  `/public/enc/*` ignore rule as G7 confirmed; `git status` shows no decrypted file.
- `tsconfig.json`: Astro's (`astro/tsconfigs/strict`), excluding `dist/`, `.tmp/` and
  `presentations/`, so neither scratch nor the owner's talk material is compiled.
  `eslint.config.mjs`: drop the Next config; Phase 3 settles the lint setup, and until then
  `npm run lint` may be removed (say so in the log).
- `.gitignore`: add `dist/` and `.astro/`; remove the Next-only entries (`/.next/`, `/out/`,
  `next-env.d.ts`, `_pagefind/`).
- `astro.config.mjs`: the site title `chillweb.net`, the logo (`/enc/code.svg`), the favicons and
  apple-touch icon the old `src/app/layout.tsx` linked, the Expressive Code dark theme Phase 0
  chose, and Starlight's default dark theme otherwise (D4): no custom CSS, and the footer without
  Nextra's credit.
- Vercel Analytics 2 as Phase 0's G6 found it.
- A placeholder home page, plus one existing page copied as a sample of text and a titled code
  block (`homepage/common.mdx`); Phase 2's move replaces both.
- ⛔ **Operator gate (D4):** with the site built, take screenshots of the home page and the sample
  page in `npm run preview` (dark mode, desktop and a narrow width), and record the question for the
  owner: `decision add CW-1 --phase 2 open "Is Starlight's default dark theme right to build on?"
  --options "A: build on it as is · B: restyle first (a new ticket)" --recommend "A, because …"`.
  That locks Phase 2 until the owner rules. Hand back with the screenshots and the command for a
  local preview (`npm run preview` in the `cw-1-astro` worktree). A restyle is a later ticket, only
  if the owner asks for one.

**Acceptance criteria:** `npm install` (decrypting `public/enc`), `npm run build` and
`npm run preview` succeed at the root on the branch; the preview shows the logo, favicons, search
box and the sample page in the default dark theme; the tree has no Next or Nextra file or package
the first bullet lists; `git status` shows no decrypted file; the D4 entry is open on Phase 2 with
the screenshots in the hand-back.

**Completion log** — _status: ⬜ not started_

## Phase 2 — Content move

**Provisional:** written from Phase 0's expected outcomes.

**Goal:** Every page and image in the Starlight site, at the same URL (D2).

**Build:**

- `git mv src/content/<topic> src/content/docs/<topic>` for every topic and `src/content/index.mdx`
  (keeping each file's history), keeping the folder layout and file names, so each URL stays the
  same. Images move with their pages (`img/` folders) and stay relative. Remove Phase 1's sample
  page.
- Frontmatter and syntax as Phase 0's G2 and G4 mapped them: a `title` on every page,
  `sidebar.label` for `sidebarTitle`, code-block titles, the `/regex/` markers.
- The sidebar as G3 found it.
- Internal links as G8 settled: every relative link (`./common`, `./img/…`; about 18 across
  `homepage/`, `scanner/` and `uptime_kuma/`) resolves to the same target as on the live site.
- `/nextjs/*` moves as it is here; Phase 4 moves it to its new section (D3).
- Write the URL list (every current path, from `main`'s `src/content/`) into the completion log and
  check each against the preview build. ⛔ A path that can't stay without real work: stop,
  `decision add CW-1 --phase 2 paused …`, and hand back (D2).

**Acceptance criteria:** `npm run build` succeeds with no broken-link or frontmatter error; every
path in the URL list returns its page in `npm run preview`, and every internal link on a rendered
page opens its target; search finds a phrase from each section; spot screenshots of one page per
section beside the live site.

**Completion log** — _status: ⬜ not started_

## Phase 3 — Dependencies

**Provisional:** written from Phase 0's expected outcomes.

**Goal:** Every dependency at its current release, and nothing left that only Nextra needed.

**Build:**

- `astro`, `@astrojs/starlight`, `@vercel/analytics` (2.x), `@types/node` (the current LTS major),
  `typescript`, and the lint setup (eslint 10 with an Astro plugin, or none: say which in the log),
  each at its latest release; `npm audit` clean.
- No `overrides` (the `zod` pin was Nextra's), no `pagefind` devDependency and no `postbuild`:
  search is Starlight's (G5).
- Confirm against Phase 1's removal list that no Next, React or Nextra package or file is left, and
  `package-lock.json` holds none.

**Acceptance criteria:** `npm outdated` lists nothing; `npm audit` reports 0 vulnerabilities;
`npm run lint` (if kept) passes; the build and the Phase 2 URL list still pass.

**Completion log** — _status: ⬜ not started_

## Phase 4 — Docs

**Provisional:** written from Phase 0's expected outcomes.

**Goal:** Every doc describes the Astro site.

**Build:**

- The README: what the site is, the commands, encrypted files, search, the deploy, and the Gitleaks
  hook section kept as it is, in place of the `create-next-app` boilerplate.
- `AGENTS.md`: rewrite "The site" and "Commands" for Astro + Starlight (the pages under
  `src/content/docs/`, Starlight's search, `npm run preview`), and drop "Pinned for Nextra".
  Check `.claude/rules/`, `docs/` and `CLAUDE.md` for other Next or Nextra references.
- D3: move the site's own build notes (`nextjs/index.mdx`, `nextjs/favicon.mdx`,
  `nextjs/encrypted_git_files.mdx`) to a "This site" section at `/site/`, rewritten for the Astro
  setup, with a redirect from each old `/nextjs/…` path to its new one, served as G8 found. These
  are the only redirects (D2). Update the URL list in Phase 2's log: the three old paths now
  redirect.

**Acceptance criteria:** no doc or page names Next.js, Nextra or `build-search-index.sh` except as
history; the rewritten pages build and render; each old `/nextjs/…` path redirects to its new page
in `npm run preview`; `index check` passes.

**Completion log** — _status: ⬜ not started_

## Phase 5 — Cut-over ready

**Provisional:** written from Phase 0's expected outcomes.

**Goal:** `cw-1-astro` is ready to become `main`: current with `main`, built as Astro on Vercel,
and checked locally end to end (D5).

**Build:**

- Merge `main` into `cw-1-astro` (`Merge main into cw-1-astro (ATR-<n>)`), so the cut-over merge
  is clean; site files resolve toward the branch.
- Commit a `vercel.json` with `"framework": "astro"` (and any build settings G6 found), so the
  branch builds as Astro whatever the project's preset says.
- ⛔ Leave `"integrationBranch": "cw-1-astro"` as it is: this phase's `phase check` and
  `phase merged` run against `cw-1-astro`. Phase 6 sets it back.
- Check the result locally (D5): from a clean install (`npm ci`, which decrypts `public/enc`),
  `npm run build` and `npm run preview`, covering every path in the URL list, internal links, the
  `/nextjs/*` redirects, search, the encrypted images and logo, and the Analytics script in the
  page head. The phase hands back on that evidence, and the Director merges it into `cw-1-astro`.

**Acceptance criteria:** the hand-back's evidence covers every path in the URL list, internal
links, the redirects, search, the encrypted images and the Analytics script; the branch has no Next
or Nextra file or package; `npm audit` clean; `vercel.json` names the Astro framework.

**Completion log** — _status: ⬜ not started_

## Phase 6 — Go live (the owner)

**Provisional:** written from Phase 0's expected outcomes.

**Goal:** The Astro site is the deployed site, and the Nextra one is gone.

**Build:** ⛔ An operator gate (D5), never delegated: the owner works it, in their own session or
with an agent at their side. It starts once Phase 5 has merged into `cw-1-astro`.

- In the `cw-1-astro` worktree, set `"integrationBranch"` in `docs/tracker.json` back to `main`,
  and commit.
- The owner switches the project's framework preset to Astro in Vercel's dashboard, merges
  `cw-1-astro` into `main` and pushes `main`, which deploys.
- Check the live site: every path in the URL list, internal links, the `/nextjs/*` redirects,
  search, the encrypted images and logo, and Analytics receiving page views. Record the result in
  this phase's completion log.
- Close: the proposal's frontmatter becomes `status: fixed`, then `index generate`; the status line
  and the queue row go ✅; the `cw-1-astro` worktree and branch are removed.
- **Rollback:** first set the Vercel preset (and any build setting changed) back to Next.js, then
  revert the cut-over merge on `main` and push the revert, so Vercel builds the Nextra site with
  Next's settings. If a deployment ran before the preset was restored, redeploy the revert in
  Vercel once it is.

**Acceptance criteria:** the live site passes Phase 5's checks, and Analytics records a visit;
`main`'s `docs/tracker.json` names `main`; the proposal is `status: fixed`.

**Completion log** — _status: ⬜ not started_

## Decisions

<!-- One `### D<n>: <question>` entry per question the owner owes, made with `decision add`
     and ruled with `decision rule` (the `decision` skill). -->

### D1: Where is the Astro site built until cut-over: in an astro/ folder beside Nextra, or in place on one long-lived branch?
**Status:** ✅ overturned · for phases 1, 2, 3 and 4
**Options:** A: astro/ folder on main, each phase merges, Nextra keeps deploying · B: replace in place on one branch that merges only at cut-over **Recommend:** A, because main deploys on every push: A lets each phase merge and be checked on its own while the live site stays on Nextra; B leaves five phases of work unmerged on one branch
**Ruling** (operator, relayed by the Director, 2026-12-10): "1. B" → one long-lived branch (cw-1-astro) replaces Nextra in place and merges into main only at the cut-over; Phases 1–5 rewritten for it

### D2: Do all current URLs stay exactly as they are?
**Status:** ✅ confirmed · for phase 2
**Options:** A: keep every path (same folders and file names) · B: let paths change where Starlight's defaults differ, with redirects **Recommend:** A, because links and bookmarks to the notes keep working with no redirect list to maintain
**Ruling** (operator, relayed by the Director, 2026-12-10): "2. A, unless it becomes complicated, then discuss" → every current path stays; if keeping a path gets complicated, the phase stops and asks the owner (decision add, paused) rather than adding redirects on its own

### D3: The site's own build notes live under /nextjs/ (titled NEXT.js): keep that section, or move it?
**Status:** ✅ confirmed · for phase 4
**Options:** A: keep /nextjs/ and retitle the pages · B: move to a neutral /site/ section (This site) with redirects from /nextjs/* · C: drop the Next-specific pages, keep only the encrypted-files how-to **Recommend:** B, because after the move a NEXT.js section would describe the wrong framework, and redirects keep the old links working
**Ruling** (operator, relayed by the Director, 2026-12-10): "3 A" → the letters differ: the Director offered the owner 'A: move them to a section like "This site", with redirects from the old /nextjs/ URLs', which is this entry's option B (its recommendation), so this confirms B. The /nextjs/ pages (index.mdx, favicon.mdx, encrypted_git_files.mdx) move to the new section, and their redirects are the one exception to D2's keep-every-path rule

### D4: How should the new site look: Starlight's default theme with the current logo, favicons and dark code theme, or restyled to match the Nextra site?
**Status:** ✅ confirmed · for phase 1
**Options:** A: Starlight default plus logo, favicons, dark-plus-like code theme, footer without the Nextra credit · B: restyle to match the current look **Recommend:** A, because it is the least code to keep current, which is the point of the move; styling can be its own ticket later
**Ruling** (operator, relayed by the Director, 2026-12-10): "4. start with the default dark theme and present that to me. We can restyle after if I want" → once the default dark theme is built, the phase stops at an operator gate for the owner to look at it in a local preview; restyling is a later ticket, only if the owner asks

### D5: How is the cut-over checked before it deploys, and who switches Vercel to Astro?
**Status:** ✅ overturned · for phase 5
**Options:** A: push the cut-over branch for a Vercel preview deployment, check it, then the owner switches the framework preset and merges · B: local build and preview only, then the owner switches the preset and merges **Recommend:** A, because a preview runs Vercel's own build, Analytics and paths before main changes; it needs one branch push, which the owner approves
**Ruling** (operator, relayed by the Director, 2026-12-10): "5. B" → local build and preview only, no Vercel preview push; the owner switches the Vercel preset, merges and pushes, then checks the live site
