# Plan: Move the site from Nextra to Astro + Starlight (CW-1)

**Status:** Phase 0 ⬜ · Phase 1 ⬜ · Phase 2 ⬜ · Phase 3 ⬜ · Phase 4 ⬜ · Phase 5 ⬜

Requirements: [the CW-1 proposal](../proposals/astro-starlight-migration.md). Rebuild the site on
Astro + Starlight with every page, image and URL kept, bring every dependency current (the held
majors included, the `zod` pin and `build-search-index.sh` gone), and update all documentation.

## How to work this plan

- One phase per session, in order. Read [AGENTS.md](../../AGENTS.md), the
  [planning rules](../../.claude/rules/planning.md) and every earlier phase's completion log first:
  the plan is the intent, the logs are the reality. Set the phase 🟡 in the status line and its
  completion log when you start.
- **`main` deploys.** Vercel builds every push to `main`, so until Phase 5 the Nextra site stays the
  deployed one: each phase leaves the repo root's Nextra build untouched, and the new site lives in
  `astro/` (D1). ⛔ No push and no Vercel change before Phase 5, and Phase 5's only under its own
  gates.
- Close a phase with evidence (command output, a local build, screenshots), its completion log
  below, the status line and the queue row (Status and Notes only). Merging, pushing and removing a
  worktree or branch are not the worker's steps: the owner does them, or a Director after
  `phase check`.
- Every commit names its Atrium card (`ATR-<n>`). Never skip the pre-commit hook.
- A question the owner owes is a `## Decisions` entry (`decision add`), never a guess left in prose.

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
  override; the Node version Vercel builds with meets Astro's minimum; and, from Vercel's docs, a
  project's Root Directory setting can build `astro/` (for D1 and D5).
- **G7 — Encrypted files.** `decrypt-files.sh` decrypts each `.enc` beside itself and reads
  `.env.local` from the working directory. Work out how `astro/` gets the `.enc` inputs and its
  plaintext (copy the `.enc` files into `astro/public/enc` and run the script there, or point Astro's
  `publicDir` at the root `public/`), and that Astro serves the plaintext (logo `/enc/code.svg`,
  the favicons) as Next does.
- **G8 — URLs and links.** Astro's `build.format` and `trailingSlash` settings, and Vercel's, give
  the current paths (`/homepage/common`, no trailing slash). The pages' relative links (`./common`,
  `./img/…`) resolve the same from Starlight's output, or the content move rewrites them.

**On fail:** G1 → stop the plan and take it to the owner (another framework, or stay on Nextra).
G2–G7 → record what differs in the completion log, rewrite the affected phases, and add a
`## Decisions` entry for any choice that is the owner's.

**Acceptance criteria:** each gate marked pass or fail with its evidence (a link to the docs or
release page, or the scratch project's output); the versions for Phase 1 listed; Phases 1–5
confirmed or rewritten.

**Completion log** — _status: ⬜ not started_

## Phase 1 — Build: the Starlight site in `astro/`

**Provisional:** written from Phase 0's expected outcomes and D1's recommended layout (`astro/`).

**Goal:** A Starlight site in `astro/` that builds locally with the site's chrome, before any
content moves.

**Build:**

- Scaffold Astro + Starlight in `astro/` at the versions Phase 0 listed, npm as the package manager.
- `astro.config.mjs`: the site title `chillweb.net`, the logo (`/enc/code.svg`), the favicons and
  apple-touch icon the current `src/app/layout.tsx` links, the Expressive Code theme Phase 0 chose,
  and the look D4 settles.
- Vercel Analytics 2 as Phase 0's G6 found it.
- Encrypted files as G7 settled. ⛔ Before any plaintext lands in `astro/`, the root `.gitignore`
  ignores it as it does `/public/enc/*` (for the copy layout: `/astro/public/enc/*` with
  `!/astro/public/enc/*.enc`); `git status` shows no decrypted file.
- Keep the root's Nextra files and scripts as they are. Before scaffolding, exclude `astro/` (and
  `.tmp/`) from the root `tsconfig.json` (its `**/*.ts` include would compile Astro's files in the
  Nextra build) and from the root `eslint.config.mjs`.

**Acceptance criteria:** `npm run build` in `astro/` succeeds and `npm run preview` shows the empty
site with logo, favicons and search box; the root `npm run build` and `npm run lint` still pass
unchanged; `git status` shows no decrypted file.

**Completion log** — _status: ⬜ not started_

## Phase 2 — Content move

**Provisional:** written from Phase 0's expected outcomes and D1's recommended layout (`astro/`).

**Goal:** Every page and image in the Starlight site, at the same URL.

**Build:**

- Copy `src/content/**` into `astro/src/content/docs/`, keeping the folder layout and file names, so
  each URL stays the same (D2). Images move with their pages (`img/` folders) and stay relative.
- Frontmatter and syntax as Phase 0's G2 and G4 mapped them: a `title` on every page,
  `sidebar.label` for `sidebarTitle`, code-block titles, the `/regex/` markers.
- The sidebar as G3 found it.
- Internal links as G8 settled: every relative link (`./common`, `./img/…`; about 18 across
  `homepage/`, `scanner/` and `uptime_kuma/`) resolves to the same target as on the live site.
- Write the URL list (every current path) into the completion log and check each against the
  preview build.
- Content freeze: from this phase to Phase 5, a page edit goes into both copies, or waits.

**Acceptance criteria:** `npm run build` in `astro/` succeeds with no broken-link or frontmatter
error; every path in the URL list returns its page in `npm run preview`, and every internal link on
a rendered page opens its target; search finds a phrase from
each section; spot screenshots of one page per section beside the live site.

**Completion log** — _status: ⬜ not started_

## Phase 3 — Dependencies

**Provisional:** written from Phase 0's expected outcomes and D1's recommended layout (`astro/`).

**Goal:** Every dependency the new site uses at its current release, and nothing left that only
Nextra needed.

**Build:**

- In `astro/package.json`: `astro`, `@astrojs/starlight`, `@vercel/analytics` (2.x),
  `@types/node` (the current LTS major), `typescript`, and the lint setup (eslint 10 with an Astro
  plugin, or none: say which in the log), each at its latest release; `npm audit` clean.
- No `overrides`: the `zod` pin is Nextra's. No `pagefind` devDependency and no `postbuild`: search
  is Starlight's (G5).
- List in the completion log every root package that goes at cut-over (`next`, `nextra`,
  `nextra-theme-docs`, `react`, `react-dom`, `@types/react*`, `eslint-config-next`, `pagefind`) and
  every root file (`next.config.ts`, `src/app/`, `src/mdx-components.ts`, `src/interfaces.ts`,
  `build-search-index.sh`, `next-env.d.ts`).

**Acceptance criteria:** `npm outdated` in `astro/` lists nothing; `npm audit` reports 0
vulnerabilities; the build and the Phase 2 URL list still pass.

**Completion log** — _status: ⬜ not started_

## Phase 4 — Docs

**Provisional:** written from Phase 0's expected outcomes and D1's recommended layout (`astro/`).

**Goal:** Every doc describes the Astro site.

**Build:**

- Write the new README for `astro/` (what the site is, the commands, encrypted files, search, the
  deploy, the Gitleaks hook section kept as it is), to replace the root's `create-next-app`
  boilerplate at cut-over.
- Draft the new `AGENTS.md` "The site" and "Commands" sections for the Astro layout.
- Rewrite the site's own build notes (`nextjs/index.mdx`, `nextjs/encrypted_git_files.mdx`,
  `nextjs/favicon.mdx`) in their `astro/` copies for the Astro setup, under the section name and
  path D3 settles, with redirects from the old paths if they move.
- `.gitignore` entries for Astro (`dist/`, `.astro/`), to replace the Next ones at cut-over.

**Acceptance criteria:** no doc in `astro/` names Next.js, Nextra or `build-search-index.sh` except
as history; the rewritten pages build and render; the drafts are ready to drop in at Phase 5.

**Completion log** — _status: ⬜ not started_

## Phase 5 — Cut-over

**Provisional:** written from Phase 0's expected outcomes and D1's recommended layout (`astro/`).

**Goal:** The Astro site is the deployed site, and the Nextra one is gone.

**Build:**

- Move `astro/` to the repo root, replacing the Nextra files and packages Phase 3 listed; put in the
  Phase 4 README, `AGENTS.md` sections and `.gitignore`. Remove `build-search-index.sh`, the
  `postbuild` script and the `zod` override.
- Commit a `vercel.json` with `"framework": "astro"` (and any build settings G6 found), so the
  branch builds as Astro whatever the project preset says.
- Check the result as D5 settles: a local build and preview, and, if D5 says so, a Vercel preview
  deployment of the branch (its one push approved by the owner), covering the URL list, internal
  links, search, the encrypted images and Analytics. The phase hands back on that evidence.
- ⛔ Operator gate, after the hand-back: the owner (or a Director under the approval) merges into
  `main`, and the owner pushes `main`, which deploys; the owner switches the project's preset in
  Vercel's dashboard if `vercel.json` doesn't settle it. Then the URL list, search, images and
  Analytics are checked on the live site, and the result is added to this phase's completion log.
- **Rollback:** revert the cut-over merge on `main` and push the revert (and restore the Vercel
  preset if it changed); Vercel redeploys the Nextra site.

**Acceptance criteria:** the hand-back's evidence covers every path in the URL list, internal links,
search, the encrypted images and Analytics; the branch has no Next or Nextra file or package;
`npm audit` clean. After the owner's push, the live site passes the same checks.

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
