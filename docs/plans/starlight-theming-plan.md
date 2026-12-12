---
id: CW-3
approved:
  date: 2026-12-11
  via: "queue it"
  phases: all
---

# Plan: Restyle the Starlight site to the old green, dark-only look (CW-3)

**Status:** Phase 0 ✅ · Phase 1 ✅ · Phase 2 ✅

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

**Completion log** — _status: ✅ done_

Spike only: every scratch edit (a `custom.css`, the two overrides, `astro.config.mjs` and four
pages' frontmatter) was reverted before the commit; what landed is this log, the plan fixes below
and the queue row. Notes, scripts and screenshots in `.tmp/cw-3-p0/` (outside git).

- **Versions:** `npm install` in the worktree, no `package.json` or lockfile change. Installed
  `@astrojs/starlight` 0.43.3 and `astro-expressive-code` 0.44.4, as `package-lock.json` pins them
  (Astro 7.5.1). Read: Starlight's CSS, overrides, frontmatter and configuration pages, Expressive
  Code's style-overrides reference, and the installed source (`dist/style/props.css`,
  `dist/components/*.astro`, `dist/utils/routing/data.js`). Vercel's git docs state no clone depth;
  G7's route makes it moot (no shown date comes from git).
- **Evidence:** `npm run build` (18 pages, Pagefind 21 files) and `npx tsc --noEmit` (0) with the
  scratch edits; built HTML and CSS grepped; `astro preview` on :4329 swept in an Atrium browser at
  1440 × 900 and 390 × 844 with `prefers-color-scheme: light` emulated and
  `localStorage['starlight-theme'] = 'light'`, computed styles read with `browser eval`.
  Screenshots: `local_{_,homepage,homepage_common,scanner,mac_dvd,site_encrypted_git_files}-{1440,390}.png`,
  `local_homepage-390-menu.png`.
- **G1 Colours — pass.** Dark is Starlight's unattributed `:root` block (light is
  `:root[data-theme='light']`), so an unlayered `:root { … }` in `customCss` wins (Starlight's own
  CSS sits in `@layer starlight.*`). Set there: `--sl-color-accent-low/-/-high`,
  `--sl-color-white`, `--sl-color-gray-1`/`-2` (`#e4e7ec`, body text is `--sl-color-text` =
  gray-2), `--sl-color-gray-5`/`-6` and `--sl-color-hairline-shade` (`#262626`: header and sidebar
  borders use hairline-shade, the title band hairline = gray-6, the TOC gray-6),
  `--sl-color-black`, `--sl-color-bg-nav`, `--sl-color-bg-sidebar` (`#111111`) and
  `--sl-content-width: 52rem`. Measured: body, header and sidebar `rgb(17,17,17)`, text
  `rgb(228,231,236)`, header border `rgb(38,38,38)`. Selectors: current sidebar entry
  `.sidebar-content a[aria-current='page']` (+ `:hover`, `:focus`; Starlight paints it
  `--sl-color-text-invert` on `--sl-color-text-accent`, so override `color` and `background-color`
  there) → `rgb(34,197,94)` on `rgb(5,46,22)`; page title `main h1#_top` (Starlight's
  `PageTitle`, white by default); content headings `.sl-markdown-content h2` / `h3` → emerald /
  teal, leaving the TOC's "On this page" `h2` white and the sidebar untouched.
- **G2 Dark only — pass.** `ThemeProvider.astro` = one `<script is:inline>` setting
  `document.documentElement.dataset.theme = 'dark'`; `ThemeSelect.astro` an empty file. With OS
  light and stored `light`: `data-theme` `dark`, zero `starlight-theme-select` elements and zero
  `select`s at 1440 and 390 px (the mobile menu's `.mobile-preferences` holds only the empty social
  icons). No flash: the inline script is the only theme code left in `dist/` (grep for
  `starlight-theme` and `prefers-color-scheme: light`: none), and dark is the `:root` default, so
  the page is dark even before it runs. **Gotcha for Phase 1:** with the selector gone, the
  header's `.social-icons::after` divider still draws a stray 1 px vertical line at the right end
  (1440 px); hide it in `custom.css`. The mobile menu button stays Starlight's white circle (a
  Phase 1 look call, not a hook).
- **G3 Logo and title — pass, CSS only.** `.site-title img { filter: invert(0.5) sepia(1)
  saturate(5) hue-rotate(175deg) }` tints the logo blue as PROD; `.site-title { color: #fff;
  font-size: var(--sl-text-base) }` gave a white 16 px title. No `SiteTitle` override needed.
- **G4 Code background — pass, with two notes.** `expressiveCode.styleOverrides.codeBackground:
  '#111111'` sets `--ec-codeBg` and `--ec-frm-edBg`, but terminal frames (`bash` blocks, on
  `/scanner`, `/site`, `/mac/dvd`) keep `--ec-frm-trmBg: #1e1e1e`: also set
  `styleOverrides.frames.terminalBackground`. Token colours: diffing a page's `--0:` token styles
  against a `dev` build, the only change is comments going from `#74A061` to `#6A9955`: Expressive
  Code lifts low-contrast tokens (`minSyntaxHighlightingColorContrast`) and on `#111` dark-plus's
  own comment colour passes unaided. So `dark-plus` is kept and comes out truer, not changed.
- **G5 Sidebar label — pass.** `sidebar: { label: Overview }` on `homepage/index.mdx`: its entry
  reads "Overview", the group stays "Homepage", the page `<h1>` and `<title>` stay "Homepage".
- **G6 TOC — pass.** `tableOfContents: false` on `homepage/common` and `mac/dvd`: no
  `starlight-toc` and no `mobile-starlight-toc` at either width. The content column takes the
  space: 832 px (the full 52rem) without the TOC, 788 px on pages with it, at 1440 px.
- **G7 Last updated — pass, with config `lastUpdated` left off (the default).**
  `getLastUpdated` in `dist/utils/routing/data.js` returns a frontmatter `Date` as is and calls git
  only when the frontmatter says `true` or has no date and the config says `true`. Measured: with
  the config off, `lastUpdated: 2025-10-20` and `2024-03-15` render "Oct 20, 2025" and
  "Mar 15, 2024", and pages with no date show no line; the same in a `git clone --depth 1` of
  `dev` built locally with the same scratch edits. With the config on, the dated pages are the
  same but undated pages show a git date, which differs between the full checkout (Dec 11, 2026)
  and the depth-1 clone (Dec 12, 2026, the clone's one commit): so Phase 2 leaves `lastUpdated`
  out of the config, and every page that should show a date needs one in its frontmatter.
  **Narrower than the gate's wording** (codex review): a build still runs git, since
  `dist/integrations/vite-virtual-modules.js` calls `getAllNewestCommitDate` (`git rev-parse`,
  `git log … -- src/content/docs`) for its `virtual:starlight/git-info` module whatever
  `lastUpdated` says. With the config off those dates are collected but never shown: a dated page
  renders its frontmatter date and an undated one renders none, in a full or a depth-1 checkout.
  That is what the owner's rule needs, so G7 passes on what is shown, not on git going unread.
- **G8 Edit link — pass.** `editLink: { baseUrl: 'https://github.com/chilltemp/chillweb.net/edit/dev/' }`
  builds `…/edit/dev/src/content/docs/index.mdx`, `…/homepage/index.mdx`,
  `…/homepage/common.mdx`: the base plus the entry's repo path, the right file.
- **Plan fixes:** Phase 1 step 1 gains the divider rule, step 3 the terminal background; Phase 2
  step 3 drops the `lastUpdated` config; both **Provisional** markers removed.

## Phase 1 — Palette, logo and dark only

**Goal:** The site looks like PROD in colour: the old greens on neutral near-black, the logo
tinted, the title white, code blocks on the page colour, a wider column, and dark only.

**Build:**

1. Add `src/styles/custom.css` with the [target values](#target-values), using the selectors
   Phase 0 recorded, each block commented with what it restyles, plus a rule hiding the header's
   `.social-icons::after` divider (left stray once the theme selector goes; G2). Register it in
   `astro.config.mjs` (`customCss: ['./src/styles/custom.css']`).
2. Add `src/components/ThemeProvider.astro` (always dark) and `src/components/ThemeSelect.astro`
   (empty), and register both under `components` beside `Head`, each with a one-line comment.
3. Set the code block background in `expressiveCode`: `styleOverrides.codeBackground` and
   `styleOverrides.frames.terminalBackground` (terminal frames ignore `codeBackground`; G4); keep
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

**Completion log** — _status: ✅ done_

- **Landed:** `src/styles/custom.css` (palette, `--sl-content-width: 52rem`, page `h1`/`h2`/`h3`,
  current sidebar entry, logo tint and title, the hidden `.social-icons::after` divider), registered
  as `customCss`; `src/components/ThemeProvider.astro` (one inline script setting
  `data-theme="dark"`) and an empty `ThemeSelect.astro`, registered beside `Head`;
  `expressiveCode.styleOverrides` `codeBackground` and `frames.terminalBackground` `#111111`,
  `dark-plus` kept; one or two lines each in the README's intro and AGENTS.md's "The site".
- **Checks:** `npm run build`: 18 pages, Pagefind index. `npx tsc --noEmit`: 0. **Gotcha:** in a
  fresh worktree `tsc` fails (`Cannot find module 'astro:content'`) until a build (or
  `astro sync`) has written `.astro/types`; run it after the build.
- **Screenshots** (`.tmp/cw-3-p1/`, `astro preview` on :4331, Atrium browser, OS light emulated
  and `localStorage['starlight-theme'] = 'light'`): `local_<page>-{1440,390}.png` beside
  `prod_<page>-{1440,390}.png` for `_`, `homepage`, `homepage_common`, `scanner`,
  `site_encrypted_git_files` (PROD `/nextjs/…`), `mac_dvd`; `local_homepage-390-menu.png`.
  Computed values and the sweep script in `sweep.log` and `scripts/sweep.sh`.
- **Computed, all six pages, both widths:** `body` `rgb(228,231,236)` on `rgb(17,17,17)`; header
  and sidebar `rgb(17,17,17)`, header border `rgb(38,38,38)`; page `h1` `rgb(34,197,94)`; `h2`
  `rgb(16,185,129)`, `h3` `rgb(20,184,166)` where present; current sidebar entry
  `rgb(34,197,94)` on `rgb(5,46,22)`; links `rgb(187,247,208)`; title `rgb(255,255,255)`; logo
  filter `invert(0.5) sepia(1) saturate(5) hue-rotate(175deg)`; code `pre` `rgb(17,17,17)`;
  content column 788 px at 1440 with the TOC (832 px without, Phase 0's G6), 358 px at 390.
- **Dark only:** `data-theme` `dark` with stored `light` and OS light on every page; zero theme
  selectors at 1440 and 390 px, the open mobile menu included; divider `::after` `display: none`.
  No flash: `dist/` holds no `starlight-theme` read and no `prefers-color-scheme: light` rule; the
  only theme code is the inline `dataset.theme = 'dark'`, and dark is the `:root` default anyway.
- **Contrast on `#111`:** body text 15.23:1, links 15.58:1, `h1` 8.29:1, `h2` 7.44:1, `h3`
  7.59:1, title 18.88:1; current sidebar entry green on `#052e16` 6.54:1. All pass AA (4.5:1).
- **Calls made by screenshot (the plan left them open):** code blocks on `#111`, the page colour,
  not PROD's black (they read as one surface with the page). The mobile menu button stays
  Starlight's light circle (Phase 0 noted it as a look call; it matches no target value and reads
  well on `#111`), left for Phase 2's full check to revisit if the owner wants it changed.
- **Review (codex), low, fixed:** the unconditional `:root` palette overrode Starlight's print
  palette, so a print came out on `#111`. The colour rules (palette, headings, current entry, title
  colour) now sit in `@media screen`; the column width, logo tint, title size and divider rule stay
  for every medium. Re-checked: rebuilt (18 pages), `tsc` 0, the screen sweep identical
  (`sweep2.log`); with print media emulated `/scanner` reads `body` `rgb(53,56,65)` on white and
  headings `rgb(23,24,28)`, Starlight's print palette. **Gotcha for Phase 2:** a new colour rule in
  `custom.css` goes inside the `@media screen` block.

## Phase 2 — Page chrome, full check and close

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
3. In `astro.config.mjs`: `editLink: { baseUrl: 'https://github.com/chilltemp/chillweb.net/edit/dev/' }`
   (G8), and no `lastUpdated` key: off, its default, so only a frontmatter date shows, never a git
   date (G7; Starlight still runs `git log` during the build, but doesn't use it).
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

**Completion log** — _status: ✅ done_

- **Landed:** `sidebar: { label: "Overview" }` on `homepage/`, `site/` and `uptime_kuma/index.mdx`;
  `tableOfContents: false` on the six headingless pages (re-checked with `grep -cE '^#{2,3} '`:
  still exactly those six at 0); `editLink.baseUrl` `…/edit/dev/` in `astro.config.mjs`, no
  `lastUpdated` key; a `lastUpdated:` date on all 17 pages (table below); a "Page frontmatter"
  bullet in AGENTS.md's "The site" (date rule, TOC rule, Overview label); the proposal
  `status: fixed`, the queue row ✅ and the index line.
- **Seeded dates.** Each page's `git log --follow` on `dev`, diffs read newest first. Skipped as
  formatting-only: `a09e627` (H1 → `title`, `filename=` → `title=`, GitHub alerts → asides,
  sanitize_button's marker syntax, Nextra-only frontmatter dropped; word-diffed, no prose change),
  the 100 % renames `fef7e49`, `0b511a7` and `2829025` (`syncthing_widgits` → `syncthing_widgets`,
  0 lines). Author and committer dates agree on every source commit.

  | Page | lastUpdated | From |
  | --- | --- | --- |
  | `index` | 2025-10-20 | `66c1a5d` scanner (intro reworded) |
  | `homepage/index` | 2025-06-30 | `f89f0d5` images, nextjs notes (sentence added) |
  | `homepage/common` | 2025-06-26 | `af21489` homepage docs (created) |
  | `homepage/custom_themes` | 2025-06-29 | `ade88d5` homepage theme (created) |
  | `homepage/external_ip` | 2025-06-26 | `6ec963a` homepage details (created) |
  | `homepage/favorites_bar` | 2025-06-29 | `ade88d5` homepage theme (code changed) |
  | `homepage/round_ms` | 2025-06-26 | `6ec963a` homepage details (created) |
  | `homepage/sanitize_button` | 2025-06-29 | `ade88d5` homepage theme (CSS block added) |
  | `homepage/syncthing_widgets` | 2025-06-26 | `a1e6598` attribution (sentences added) |
  | `homepage/using_markdown` | 2025-12-04 | `6f6e19f` updates (wording) |
  | `mac/dvd` | 2025-10-20 | `66c1a5d` scanner (created) |
  | `scanner/index` | 2025-10-20 | `66c1a5d` scanner (created) |
  | `site/index` | 2026-12-11 | `ca19657` CW-1 Phase 4 (rewritten for Astro) |
  | `site/encrypted_git_files` | 2026-12-11 | `ca19657` CW-1 Phase 4 (four bullets added) |
  | `site/favicon` | 2026-12-11 | `ca19657` CW-1 Phase 4 (paragraph and code added) |
  | `uptime_kuma/index` | 2025-06-30 | `f89f0d5` images, nextjs notes (created) |
  | `uptime_kuma/iframe_support` | 2025-06-26 | `af21489` homepage docs (wording, caution) |

- **Checks:** `npm ci` (lockfile unchanged), `npm run build`: 18 pages, Pagefind 21 HTML files,
  the same as before the phase. `npx tsc --noEmit`: 0. `astro preview` on :4332 served every page.
- **Built HTML** (`.tmp/cw-3-p2/scripts/check-dist.sh`, output `dist-full.txt`): every page's
  `<time datetime>` is its table date, its edit link is `…/edit/dev/src/content/docs/<path>.mdx`,
  and `starlight-toc` / `mobile-starlight-toc` are absent on exactly the six pages. A
  `git clone --depth 1` of `cw-3-p2` (one commit), built locally: `dist-depth1.txt` identical.
- **Browser sweep** (`.tmp/cw-3-p2/scripts/sweep.sh`, `sweep.log`): at 1440 and 390 px the
  sidebar's current entry reads "Homepage › Overview" on `/homepage` (and "This site › Overview",
  "Uptime Kuma › Overview" in the sidebar); "On this page" absent on `/`, `/homepage`,
  `/homepage/common`, present on `/scanner`, `/site/encrypted_git_files`, `/mac/dvd`; "Last
  updated" and "Edit page" at each page's foot. Search: ⌘K, "syncthing" → `/homepage/syncthing_widgets`
  first (`local_search-1440.png`).
- **Screenshots** (`.tmp/cw-3-p2/`): `local_<page>-{1440,390}.png` beside
  `prod_<page>-{1440,390}.png` for `_`, `homepage`, `homepage_common`, `scanner`,
  `site_encrypted_git_files` (PROD `/nextjs/…`), `mac_dvd`.
- **Differences from PROD, by design:** PROD's "Edit this page" sits in its right column and
  "Question? Give us feedback" has no equivalent; LOCAL's edit link and date sit at the page foot,
  Starlight's place. PROD's dates came from Nextra's git timestamps (home showed 2025-06-26);
  LOCAL's are the seeded content dates. The mobile menu button stays Starlight's light circle
  (Phase 1's call), unchanged.
- **Review (codex), low, fixed:** the closed proposal lacked its card; `atr: [ATR-761]` added to
  its frontmatter (tracker-verbs: a fix adds its card to `atr`). No site defect found.
- **Gotcha:** a fresh worktree has no `node_modules`; `npm ci` runs the decrypt `postinstall`
  from the copied `.env.local`.

## Decisions

<!-- One `### D<n>: <question>` entry per question the owner owes, made with `decision add`
     and ruled with `decision rule` (the `decision` skill). -->
