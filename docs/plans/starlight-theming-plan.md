---
id: CW-3
approved:
  date: 2026-12-11
  via: "queue it"
  phases: all
---

# Plan: Restyle the Starlight site to the old green, dark-only look (CW-3)

**Status:** Phase 0 ⬜ · Phase 1 ⬜ · Phase 2 ⬜

Requirements: [the CW-3 proposal](../proposals/starlight-theming.md), with its 2026-12-11 visual
comparison (PROD's Nextra site beside LOCAL's default Starlight) and the owner's answers. Restyle
the site CW-1 built on Starlight's default theme: the old greens on neutral near-black, the logo
tinted, dark only, folder index pages labelled "Overview", a wider content column, no empty
"On this page" panel, and "last updated" and an edit link on every page. Keep the custom code
small: one `customCss` file, two tiny component overrides and config, so Starlight upgrades stay
easy (the point of CW-1). No new dependency.

## How to work this plan

- One phase per session, in order. Read [AGENTS.md](../../AGENTS.md), the
  [planning rules](../../.claude/rules/planning.md) and every earlier phase's completion log first:
  the plan is the intent, the logs are the reality. Set the phase 🟡 in the status line and its
  completion log when you start.
- **Phases merge into `dev`, the integration branch.** A Director runs `delegate-phase CW-3` from
  the main checkout on `dev`; the worker gets its own `cw-3-p<N>` worktree off `dev`, and the
  Director checks the hand-back with `phase check`, merges it into `dev` and runs `phase merged`.
  ⛔ No push and no Vercel change from any phase: this reaches PROD with the next `dev` → `main`
  release, on the owner's word.
- Close a phase with evidence (command output, a local build, screenshots), its completion log
  below, the status line and the queue row (Status and Notes only). Merging, pushing and removing a
  worktree or branch are not the worker's steps.
- Every commit names its Atrium card (`ATR-<n>`). Never skip the pre-commit hook.
- A question the owner owes is a `## Decisions` entry (`decision add`), never a guess left in prose.
- **Screenshots:** dark, at 1440 × 900 and 390 × 844, PROD (`https://www.chillweb.net`, the old
  paths: `/nextjs/…` for `/site/…`) beside LOCAL (`npm run build` then `npm run preview`, not the
  dev server, whose toolbar covers the page foot). Use an Atrium browser pane with
  `browser cdp <pane> Emulation.setDeviceMetricsOverride` for the width. Keep them in
  `.tmp/cw-3-p<N>/`, outside git; name each file in the completion log. The six reference pages:
  `/`, `/homepage`, `/homepage/common`, `/scanner`, `/site/encrypted_git_files`, `/mac/dvd`.

## Target values

From the comparison's measurements of PROD (Tailwind's palette, which the old `styles.css` used):

| Element | Value |
| --- | --- |
| Accent low / accent / high | green-950 `#052e16` / green-500 `#22c55e` / green-200 `#bbf7d0` |
| H1 / H2 / H3 | green-500 `#22c55e` / emerald-500 `#10b981` / teal-500 `#14b8a6` |
| Page, header and sidebar background | `#111111`, one colour |
| Borders (header, sidebar, title band, TOC) | `#262626` |
| Body text | about `#e4e7ec` |
| Current sidebar entry | dark green fill (accent-low) with green text (accent), not a solid block |
| Logo | `filter: invert(0.5) sepia(1) saturate(5) hue-rotate(175deg)` (the old `.logo` rule) |
| Site title | white, about body size |
| Code block background | the page's `#111` (or black, as PROD; pick by screenshot), `dark-plus` kept |
| Content column | towards PROD's ~830 px (`--sl-content-width`, 45rem → about 52rem) |

## Phase 0 — Spike: confirm the Starlight hooks

**Goal:** Prove each Starlight and Expressive Code hook this plan uses works on the installed
versions (Starlight 0.43.3, as `package-lock.json` pins it), with pass/fail gates, before any phase
builds on it.

**Build:** Changes nothing that ships: scratch edits in the `cw-3-p0` worktree, reverted before
the hand-back, and notes in `.tmp/cw-3-p0/`. What is committed is the phase's tracker closeout
only: this plan (the completion log, the status line, plan fixes and any `## Decisions` entry) and
the queue row's Status and Notes. Start with `npm install` in the worktree (no change to
`package.json` or the lockfile) and check that the installed `@astrojs/starlight` and
`astro-expressive-code` versions match `package-lock.json`; the gates run on those. Read the Starlight docs for the installed version (CSS and styling, overriding components,
frontmatter, configuration reference) and Vercel's docs on its build's git clone, not model memory.
Gates:

- **G1 — Colours.** A `customCss` file setting `--sl-color-accent-low/-/high`,
  `--sl-color-black`, `--sl-color-gray-*`, `--sl-color-bg-nav` and `--sl-color-bg-sidebar` under
  `:root[data-theme='dark']` (or Starlight's documented selector) changes the accent, the
  backgrounds and the text in a local build. Note the exact selectors and properties that worked,
  and the selector for the current sidebar entry and for `h1`–`h3` in page content (not the
  sidebar's or the TOC's headings).
- **G2 — Dark only.** A `ThemeProvider` override that always sets `data-theme="dark"`, and an empty
  `ThemeSelect` override, give dark with no flash on load, with the OS on light, and with
  `localStorage['starlight-theme'] = 'light'` left from a past visit. The header shows no selector
  at 1440 or 390 px (the mobile menu included).
- **G3 — Logo and title.** The old CSS filter on the header logo's `img` tints it as PROD; the
  site title can be restyled with CSS alone (else note the `SiteTitle` override it needs).
- **G4 — Code background.** Expressive Code's `styleOverrides` (in `astro.config.mjs`'s
  `expressiveCode`) sets the block background without changing `dark-plus`'s token colours.
- **G5 — Sidebar label.** `sidebar: { label: 'Overview' }` in a folder's `index.mdx` renames its
  autogenerated entry and leaves the group label and the page's own title as they are.
- **G6 — TOC.** `tableOfContents: false` in a page's frontmatter removes "On this page" there,
  desktop and mobile, and the content column takes the space or stays as wide as on other pages
  (note which).
- **G7 — Last updated, from frontmatter.** The owner's rule (2026-12-11): a page's date changes
  only when its content changes, not its formatting. Starlight's git dates can't do that (CW-1's
  conversion commit edited every page, so all would read 2026-12-10, and Phase 2's own frontmatter
  edits would bump them again; Vercel's depth-10 clone makes git dates unreliable besides), so the
  date lives in each page's frontmatter. Check that `lastUpdated: <YYYY-MM-DD>` in a page's
  frontmatter shows that date, with `lastUpdated: true` in the config and with it off (note which
  setting Phase 2 needs so a page with no date shows none, not a git date), and that the build
  never reads git for it: the same date in a `git clone --depth 1` of `dev` built locally.
- **G8 — Edit link.** `editLink.baseUrl` set to
  `https://github.com/chilltemp/chillweb.net/edit/dev/` (page edits go to `dev`, per AGENTS.md)
  builds links that open the right file on GitHub (check one by URL shape; don't open an edit).

**On fail:** G1–G6 failing → rewrite the dependent phase to the hook that works (a component
override instead of CSS, say) and note it here; a hook with no working route → `decision add`
and pause. G7 failing (the frontmatter date is ignored, or a page with no date falls back to git)
→ `decision add` with what works and pause Phase 2's last-updated steps only. G8 failing → note
the working form.

**Acceptance criteria:** every gate passes or has its outcome recorded as above; nothing changed
but this plan and the queue row; each dependent phase's **Provisional** marker removed or the phase
rewritten.

**Completion log** — _status: ⬜ not started_

<!-- What landed · the evidence · every decision, deviation and gotcha a later phase consumes -->

## Phase 1 — Palette, logo and dark only

**Provisional:** written from Phase 0's expected outcomes.

**Goal:** The site looks like PROD in colour: the old greens on neutral near-black, the logo
tinted, the title white, code blocks on the page colour, a wider column, and dark only.

**Build:**

1. Add `src/styles/custom.css` with the [target values](#target-values), using the selectors
   Phase 0 recorded, each block commented with what it restyles. Register it in
   `astro.config.mjs` (`customCss: ['./src/styles/custom.css']`).
2. Add `src/components/ThemeProvider.astro` (always dark) and `src/components/ThemeSelect.astro`
   (empty), and register both under `components` beside `Head`, each with a one-line comment.
3. Set the code block background in `expressiveCode` (`styleOverrides`, per G4); keep
   `themes: ['dark-plus']`.
4. Update the docs that describe the look: the README's site section, and AGENTS.md's "The site"
   bullet (which names `astro.config.mjs`'s parts and `Head.astro`) so it names `custom.css` and
   the two overrides. Keep each change to a line or two.

Rollback: revert the phase's merge; nothing else depends on it.

**Acceptance criteria:**

- `npx tsc --noEmit` and `npm run build` pass.
- Screenshots of the six reference pages, LOCAL beside PROD at 1440 and 390 px: the accent,
  headings, backgrounds, current sidebar entry, logo and title match the target values (read the
  computed colours of `body`, `h1`, `h2` and the current sidebar entry with `browser eval`, and
  list them in the log).
- With the OS on light and `starlight-theme` set to `light` in localStorage, the site loads dark
  with no flash, and no theme selector shows at either width.
- Body text and links pass WCAG AA contrast (4.5:1) on `#111`; the current sidebar entry's text
  passes on its fill. List the ratios.

**Completion log** — _status: ⬜ not started_

<!-- What landed · the evidence · every decision, deviation and gotcha a later phase consumes -->

## Phase 2 — Page chrome, full check and close

**Provisional:** written from Phase 0's expected outcomes.

**Goal:** Folder index pages read "Overview" in the sidebar, pages with no headings have no
"On this page", every page shows its last content edit's date (from frontmatter, not git) and an
edit link; the whole site checked against
PROD, and CW-3 closed.

**Build:**

1. Add `sidebar: { label: 'Overview' }` to the frontmatter of `homepage/index.mdx`,
   `site/index.mdx` and `uptime_kuma/index.mdx` (not `scanner/index.mdx`, a single page with no
   group; not the home page, labelled `home`).
2. Add `tableOfContents: false` to the six pages with no `##`/`###` heading (checked 2026-12-11):
   `index.mdx`, `homepage/index.mdx`, `homepage/common.mdx`, `site/index.mdx`, `site/favicon.mdx`,
   `uptime_kuma/index.mdx`. Re-check with `grep -cE '^#{2,3} '` first; a page that gained a
   heading keeps its TOC.
3. In `astro.config.mjs`: the `lastUpdated` setting Phase 0's G7 chose, and
   `editLink: { baseUrl: 'https://github.com/chilltemp/chillweb.net/edit/dev/' }` (as G8 settled
   it).
4. **Seed each page's `lastUpdated:` date** (the owner's rule, 2026-12-11: a date changes only when
   the content changes, not the formatting). For each page, list its commits on `dev` with
   `git log --follow --format='%h %cs %s' -- <page>` and read each diff, newest first: the date is
   the first commit that changed the content (prose, code, a command, an image, a link). Skip
   commits that only moved the file, changed frontmatter, code-block titles or meta, aside syntax,
   whitespace or other formatting (CW-1's `fef7e49` move and `a09e627` conversion, for one, unless
   the diff shows a wording change; and this phase's own edits). Don't take PROD's shown dates:
   they don't match git (home shows 2025-06-26; its last content commit on `main` is `66c1a5d`,
   2025-10-20). List every page, its date and the commit it came from in the completion log.
5. Add a short rule to AGENTS.md's "The site" bullets: a content edit sets the page's
   `lastUpdated:` to the edit's date, a formatting-only edit leaves it alone, and a new page starts
   with its creation date; a page with no headings sets `tableOfContents: false`; a new folder's
   `index.mdx` sets the "Overview" sidebar label. Keep it to two or three lines.
6. Close CW-3: the proposal's frontmatter `status: fixed`, `index generate`, the queue row ✅.

Rollback: revert the phase's merge.

**Acceptance criteria:**

- `npx tsc --noEmit`, `npm run build` and `npm run preview` pass; the build still builds every
  page and the Pagefind index (the page count matches the build before this phase).
- The sidebar reads "Homepage › Overview", "This site › Overview", "Uptime Kuma › Overview".
- The six pages show no "On this page" at 1440 or 390 px; the pages with headings still do.
- Every page shows its seeded last-updated date, matching the completion log's table, in a local
  build and in a local build of a `git clone --depth 1` of the branch; and an edit link to
  `…/edit/dev/src/content/docs/<path>.mdx`.
- Full screenshot set, all six reference pages, LOCAL beside PROD at both widths, named in the
  log, and search still opens and finds a page.
- `queue check` and `index check` pass.

**Completion log** — _status: ⬜ not started_

<!-- What landed · the evidence · every decision, deviation and gotcha a later phase consumes -->

## Decisions

<!-- One `### D<n>: <question>` entry per question the owner owes, made with `decision add`
     and ruled with `decision rule` (the `decision` skill). -->
