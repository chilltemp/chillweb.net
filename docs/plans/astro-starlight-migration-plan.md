---
id: CW-1
approved:
  date: 2026-12-10
  via: "approve phases 1-5"
  phases: 1-5
---

# Plan: Move the site from Nextra to Astro + Starlight (CW-1)

**Status:** Phase 0 ✅ · Phase 1 ✅ · Phase 2 ✅ · Phase 3 ✅ · Phase 4 ✅ · Phase 5 ✅

Requirements: [the CW-1 proposal](../proposals/astro-starlight-migration.md). Rebuild the site on
Astro + Starlight with every page, image and URL kept, bring every dependency current (the held
majors included, the `zod` pin and `build-search-index.sh` gone), and update all documentation.
CW-1 ends when the converted site is complete and checked locally on `dev`; releasing it to
production is the periodic `dev` → `main` pull request
([Branches and releases](../../AGENTS.md#branches-and-releases)), not part of this plan.

## How to work this plan

- One phase per session, in order. Read [AGENTS.md](../../AGENTS.md), the
  [planning rules](../../.claude/rules/planning.md) and every earlier phase's completion log first:
  the plan is the intent, the logs are the reality. Set the phase 🟡 in the status line and its
  completion log when you start.
- **Phases merge into `dev`, the integration branch** (the owner, 2026-12-10;
  [Branches and releases](../../AGENTS.md#branches-and-releases)). A Director runs
  `delegate-phase CW-1` from the main checkout on `dev`; the worker gets its own `cw-1-p<N>`
  worktree off `dev`, and the Director checks the hand-back with `phase check`, merges it into
  `dev` and runs `phase merged`. `main` keeps the Nextra site, and stays the deployed one, until a
  release the owner calls. ⛔ No push and no Vercel change from any phase.
- **Page edits go to `dev`**, not `main`, from now on: `dev` holds the converted site.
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
  with `"framework": "astro"` sets the build for a project whose preset is Next.js (D5, and the
  [Release notes for the owner](#release-notes-for-the-owner)).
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

**Completion log** — _status: ✅ done_

Spike run 2026-12-10 (ATR-732) in a throwaway Starlight project, `.tmp/cw-1-spike/site/` (from
`npm create astro@latest -- --template starlight`), with the site's 17 pages, images and
`public/enc/` copied in. Nothing from it is committed. Every gate passes; G2, G3, G4 and G8 pass
with the changes below, which Phases 1–6 now carry.

**Versions for Phase 1** (npm registry, 2026-12-10): `astro` 7.5.0, `@astrojs/starlight` 0.43.2
(peer `astro` ^7.2.10; brings `astro-expressive-code` 0.44.4 and `@astrojs/mdx` 8.2.0), `sharp`
^0.35.3 (the template's, for image optimization), `@vercel/analytics` 2.0.1. Astro's engines:
Node `>=22.23.4`; local Node is 24.20.0.

- **G1 — Release activity: pass.** Astro 7.5.0 published 2026-12-10, 7.4.14 on 2026-12-01;
  Starlight 0.43.2 on 2026-11-26, 0.43.0 on 2026-11-13 (`npm view <pkg> time`). Starlight 0.43.2
  supports the current Astro major (peer `astro` ^7.2.10). `withastro/starlight` is not archived,
  last push 2026-12-09, and a maintainer (HiDeoo) closed issues and merged PRs on 2026-12-09
  (#4477, #4478, #4483).
- **G2 — Frontmatter: pass, with a conversion.** Starlight requires `title`; the raw copy fails the
  build (`InvalidContentEntryDataError … homepage/external_ip … title: Required`). Starlight
  renders `title` as the page's H1, so the body's `# H1` becomes the title and is removed. All 17
  pages have an `# H1`; 13 have no `title`. The mapping, tested by a converter script and a clean
  build:
  - `title` ← the page's `# H1` (every page).
  - `sidebar.label` ← Nextra's `sidebarTitle`, else its `title`, where it differs from the H1:
    `index` ("home"), `homepage/custom_themes` ("Custom Themes"), `homepage/favorites_bar`
    ("Favorites Bar"), `homepage/using_markdown` ("Using Markdown"),
    `uptime_kuma/iframe_support` ("iFrame Support"). The rendered sidebar then shows the same
    labels as the live one.
  - `asIndexPage` is dropped: a folder's `index.mdx` is the folder's page, at the folder's path.
  - `tags` (on `uptime_kuma/iframe_support`) and `git_link` (on `index`) pass the schema
    without error and are stripped from the page data; Nextra rendered neither. Phase 2 drops
    them.
- **G3 — Sidebar: pass, hand-written at the top level.** Starlight's default `autogenerate` keeps
  the order, but labels groups by folder name (`homepage`, `uptime_kuma`). The live sidebar labels
  each group with its index page's title, has a "Mac" group, and shows `scanner` (an index only)
  as a link. Autogenerated groups with a `label` were removed in Starlight 0.39.0 (the build
  error says so); the form that works is one group per folder with an autogenerated item list.
  Tested, and it reproduces the live labels and order:
  `{ label: 'home', slug: '' }`, `{ label: 'Homepage', items: [{ autogenerate: { directory:
  'homepage' } }] }`, the same for Mac (`mac`), NEXT.js (`nextjs`) and Uptime Kuma
  (`uptime_kuma`), and `{ slug: 'scanner' }`. A difference D4 accepts: Starlight groups are not
  links, so a folder's index page is the first entry inside its group. A new top-level folder
  needs one line in this list.
- **G4 — Code blocks: pass, with two rewrites.** Expressive Code ignores `filename="…"` (the frame
  header is empty) and takes `title="…"` (28 fences carry `filename=`). The `/regex/` marker on
  `homepage/sanitize_button` (`/your-domain-here\\.example/`) marks nothing: Expressive Code
  unescapes the meta, so it seeks a literal dot, while the code holds `your-domain-here\.example`
  with its backslash. The live site highlights that text. The string marker
  `"your-domain-here\\.example"` marks it (1 mark, tested). `expressiveCode: { themes:
  ['dark-plus'] }` takes the current theme by name.
- **G5 — Search: pass.** The build logs `[starlight:pagefind] Building search index …
  Found 18 HTML files`; `dist/pagefind/pagefind-entry.json` lists 16 pages, and
  `/pagefind/pagefind.js` serves 200 in `astro preview`. `build-search-index.sh`, the `postbuild`
  script and the `pagefind` devDependency can go.
- **G6 — Vercel: pass; two points only a live deploy proves (D5).** "You can deploy a static Astro
  app to Vercel with zero configuration"
  ([Vercel](https://vercel.com/docs/frameworks/frontend/astro),
  [Astro](https://docs.astro.build/en/guides/deploy/vercel/)). `vercel.json`'s `framework`
  "overrides the Framework Preset in the Project Settings dashboard"
  ([vercel.json](https://vercel.com/docs/project-configuration/vercel-json#framework)); the slug is
  `astro`, whose preset builds with `astro build` into `dist` (`@vercel/frameworks` 3.35.2). Node:
  Vercel builds on 26.x by default, with 24.x and 22.x available
  ([versions](https://vercel.com/docs/functions/runtimes/node-js/node-js-versions)), above Astro's
  `>=22.23.4`. Analytics: `import Analytics from '@vercel/analytics/astro'`, `<Analytics />`,
  "available in version 1.4.0 and later" ([quickstart](https://vercel.com/docs/analytics/quickstart));
  in a Starlight `Head` component override (`components: { Head: './src/components/Head.astro' }`,
  rendering Starlight's default Head and then `<Analytics />`), the built `<head>` carries the
  `@vercel/analytics` 2.0.1 script. Unproven locally: Vercel's Astro page says static sites need
  the adapter for Web Analytics, while the quickstart says the component needs none; and whether
  page views arrive. The first release checks both
  ([Release notes for the owner](#release-notes-for-the-owner)), and its rollback covers them.
- **G7 — Encrypted files: pass.** `public/` stays Astro's `publicDir`. With
  `"postinstall": "sh decrypt-files.sh ./public/enc"` in the Astro `package.json`, a bare
  `npm install` runs it and decrypts all 8 files beside their `.enc` (`npm install <pkg>` alone
  does not run the root's `postinstall`; Vercel's `npm install` does). `astro preview` serves
  `/enc/code.svg` (`image/svg+xml`) and `/enc/favicon.ico` (`image/x-icon`), 200. The favicons,
  apple-touch icon, manifest and `apple-mobile-web-app-title` go in Starlight's `favicon` and
  `head` config, and render in the built `<head>`. The logo, `logo: { src: './public/enc/code.svg' }`,
  is imported from the decrypted file and served hashed (`/_astro/code.<hash>.svg`), so the build
  needs the decrypted file, as it does now. `public/`'s five Next boilerplate SVGs (`file.svg`,
  `globe.svg`, `next.svg`, `vercel.svg`, `window.svg`) are referenced nowhere.
- **G8 — URLs and links: pass, with settings.** The live site serves `/homepage/common` (200) and
  308-redirects `/homepage/common/` to it; the apex 307s to `www`. Starlight's default writes
  sidebar links with a trailing slash (`/homepage/common/`), under which `./common` would resolve
  to `/homepage/sanitize_button/common`. `build.format: 'file'` gives `.html` sidebar links
  (`/homepage/common.html`). `trailingSlash: 'never'` with `build.format: 'directory'` gives
  `href="/homepage/common"`, writes `dist/homepage/common/index.html`, and `astro preview` serves
  every bare path 200 (`/`, `/homepage`, `/homepage/common`, `/nextjs`); a trailing slash 404s in
  the preview. On Vercel, `"trailingSlash": false` 308s a trailing slash to the bare path
  ([vercel.json](https://vercel.com/docs/project-configuration/vercel-json#trailingslash)). The
  docs don't say in so many words that Vercel serves `dist/foo/index.html` at `/foo`, so the first
  release checks it. Relative links are left as written: `./common` resolves from the bare path. Relative
  images (`./img/…`) go through Astro's image pipeline to `/_astro/<name>.<hash>.webp`; Nextra
  also served them hashed, so no image URL is a kept path. Redirects: Astro's `redirects` in a
  static build writes a meta-refresh page ("does not support status codes",
  [config reference](https://docs.astro.build/en/reference/configuration-reference/#redirects)),
  which `astro preview` serves (tested: `/nextjs/favicon` → `/site/favicon`); `vercel.json`
  `redirects` with `"source": "/nextjs/:path*"`-style sources give real 308s on Vercel
  (`permanent` defaults to `true`). D3's redirects use both: Astro's for the local preview,
  `vercel.json`'s for Vercel.

**Also found:**

- `npm audit` on a fresh Astro 7.5.0 + Starlight 0.43.2 install reports 6 moderate advisories,
  all from `css-what` 7.0.0 under `astro` → `svgo` 4.1.0 (GHSA-4x64-245j-54h4,
  GHSA-2xp8-p559-r942, GHSA-9j36-46c5-8qff; fixed in `css-what` 8.1.0, which `svgo` doesn't take
  yet). `npm audit fix --force` would downgrade to `astro` 5. Phase 3 and Phase 5's audit criterion
  is rewritten for it.
- Starlight's theme selector defaults to "Auto" (the OS's choice) and has no config option to
  start dark. Phase 1 takes its screenshots in dark mode and asks about it at the D4 gate.
- The build warns that the sitemap integration needs `site`; Phase 1 sets
  `site: 'https://www.chillweb.net'`.
- Phases 1–6 are confirmed, with the changes above written into them, and their provisional
  markers removed.

## Phase 1 — Build: Starlight replaces Next in place

**Goal:** On the integration branch, the repo root is a Starlight site that builds and previews locally with
the site's chrome in Starlight's default dark theme, before the content moves; then the owner looks
at it (D4).

**Build:**

- Scaffold Astro + Starlight at the repo root at the versions Phase 0 listed (`astro` 7.5.0,
  `@astrojs/starlight` 0.43.2, `sharp` ^0.35.3, `@vercel/analytics` 2.0.1), npm as the package
  manager, with the template's `src/content.config.ts` (Starlight's `docsLoader` and `docsSchema`)
  and `"engines": { "node": ">=22.23.4" }` (Astro's minimum). Remove the Next app and its packages: `next.config.ts`, `src/app/`,
  `src/mdx-components.ts`, `src/interfaces.ts`, `next-env.d.ts`, `build-search-index.sh`; `next`,
  `nextra`, `nextra-theme-docs`, `react`, `react-dom`, `@types/react*`, `eslint-config-next`,
  `pagefind`; the `postbuild` script and the `zod` override; `public/`'s unused Next boilerplate
  (`file.svg`, `globe.svg`, `next.svg`, `vercel.svg`, `window.svg`). List each removal in the
  completion log. Leave `src/content/<topic>/` where it is: Phase 2 moves it.
- Keep `prepare`, `postinstall` and `encrypt` in `package.json`, `public/enc/`, and the
  `/public/enc/*` ignore rule as G7 confirmed; `git status` shows no decrypted file.
- `tsconfig.json`: Astro's (`astro/tsconfigs/strict`), excluding `dist/`, `.tmp/` and
  `presentations/`, so neither scratch nor the owner's talk material is compiled.
  `eslint.config.mjs`: drop the Next config; Phase 3 settles the lint setup, and until then
  `npm run lint` may be removed (say so in the log).
- `.gitignore`: add `dist/` and `.astro/`; remove the Next-only entries (`/.next/`, `/out/`,
  `next-env.d.ts`, `_pagefind/`).
- `astro.config.mjs`, as Phase 0 tested it:
  - `site: 'https://www.chillweb.net'`, `trailingSlash: 'never'` and
    `build: { format: 'directory' }` (G8: bare paths and sidebar links without a slash);
  - Starlight's `title: 'chillweb.net'`; `logo: { src: './public/enc/code.svg', alt: 'Logo' }`
    (imported from the decrypted file, G7); `favicon: '/enc/favicon.svg'` and `head` entries for
    the rest of what the old `src/app/layout.tsx` linked (the 96×96 PNG and `.ico` icons, the
    apple-touch icon, the manifest, `apple-mobile-web-app-title`);
    `expressiveCode: { themes: ['dark-plus'] }` (G4);
  - the hand-written `sidebar` G3 tested (Phase 2's pages fill it; until then only the entries
    whose pages exist);
  - Starlight's default theme otherwise (D4): no custom CSS, and the footer without Nextra's credit.
- Vercel Analytics 2 as G6 found it: `components: { Head: './src/components/Head.astro' }`, a
  component that renders Starlight's default `Head` and then `<Analytics />` from
  `@vercel/analytics/astro`.
- A placeholder home page, plus one existing page copied as a sample of text and a titled code
  block (`homepage/common.mdx`, converted as G2 and G4 say); Phase 2's move replaces both.
- ⛔ **Operator gate (D4):** with the site built, take screenshots of the home page and the sample
  page in `npm run preview` (dark mode, desktop and a narrow width), and record the question for the
  owner. Starlight's theme selector starts on "Auto" (the OS's choice) with no setting to start dark
  (Phase 0); say so in the question, and leave a forced-dark override to the owner's answer: `decision add CW-1 --phase 2 open "Is Starlight's default dark theme right to build on?"
  --options "A: build on it as is · B: restyle first (a new ticket)" --recommend "A, because …"`.
  That locks Phase 2 until the owner rules. Hand back with the screenshots and the command for a
  local preview (`npm run preview` on `dev`). A restyle is a later ticket, only
  if the owner asks for one.

**Acceptance criteria:** `npm install` (decrypting `public/enc`), `npm run build` and
`npm run preview` succeed at the root; the preview shows the logo, favicons, search
box and the sample page in the default dark theme; the tree has no Next or Nextra file or package
the first bullet lists; `git status` shows no decrypted file; the D4 entry is open on Phase 2 with
the screenshots in the hand-back.

**Completion log** — _status: ✅ done_

Built 2026-12-10 (ATR-735) on `cw-1-p1`, off the integration branch of the time (now `dev`). The repo root is a Starlight site with a
placeholder home page and one sample page; `src/content/<topic>/` is untouched for Phase 2.

- **Added:** `astro` 7.5.0, `@astrojs/starlight` 0.43.2, `sharp` ^0.35.3 (0.35.6 installed),
  `@vercel/analytics` 2.0.1 (pinned exact, as Phase 0 listed); `"type": "module"`,
  `"engines": { "node": ">=22.23.4" }`; scripts `dev`, `build`, `preview`, `astro`.
  `astro.config.mjs` as the Build says; `src/content.config.ts` (the template's `docsLoader` and
  `docsSchema`); `src/components/Head.astro` (Starlight's `Head`, then `<Analytics />`);
  `src/content/docs/index.mdx` (placeholder, `sidebar.label: home`) and
  `src/content/docs/homepage/common.mdx` (the sample: H1 → `title`, `filename=` → `title=`). The
  sidebar holds `home` and the Homepage group only. `package-lock.json` regenerated from scratch.
- **Removed files:** `next.config.ts`; `src/app/` (`layout.tsx`, `[[...mdxPath]]/page.tsx`,
  `styles.css`, `tailwind-colors.css`); `src/mdx-components.ts`; `src/interfaces.ts`;
  `build-search-index.sh`; `public/file.svg`, `globe.svg`, `next.svg`, `vercel.svg`, `window.svg`;
  `eslint.config.mjs`. `next-env.d.ts` was never tracked and was absent from the worktree.
- **Removed packages and scripts:** `next`, `nextra`, `nextra-theme-docs`, `react`, `react-dom`,
  `@types/react`, `@types/react-dom`, `eslint-config-next`, `pagefind`, and `eslint` itself; the
  `start`, `lint` and `postbuild` scripts; the `zod` override. **`npm run lint` is removed** until
  Phase 3 settles the lint setup. `typescript` ^5 and `@types/node` ^22 stay for Phase 3 to bump.
  The lockfile still holds `pagefind` 1.6.0 (Starlight's own dependency) and `zod` 4.6.7 (Astro's):
  both transitive, neither a direct dependency nor an override (`npm ls pagefind zod`).
- **Kept:** `prepare`, `postinstall`, `encrypt`; `public/enc/` and the `/public/enc/*` ignore rule.
- `tsconfig.json`: extends `astro/tsconfigs/strict`, excludes `dist`, `.tmp`, `presentations`,
  `node_modules`. `.gitignore`: `dist/` and `.astro/` added; `/.next/`, `/out/`, `next-env.d.ts`
  and `_pagefind/` removed.

**Evidence:**

- `npm install` (fresh, no lockfile): decrypts all 8 `public/enc/*.enc`, then
  `added 277 packages … 6 moderate severity vulnerabilities` (the `css-what` advisories Phase 0
  found; Phase 3's).
- `npm run build`: `3 page(s) built`, `[starlight:pagefind] Found 3 HTML files`, sitemap written.
  Two warnings, both Starlight's with no i18n and no custom 404 page, harmless:
  `The collection "i18n" does not exist or is empty` and `Entry docs → 404 was not found`. The
  untouched `src/content/<topic>/` folders raise no warning: `docsLoader` reads `src/content/docs/`.
- Built `<head>`: the 96×96 PNG, `.ico`, SVG favicon, apple-touch icon, manifest and
  `apple-mobile-web-app-title`, plus the `@vercel/analytics` 2.0.1 script; the logo as
  `/_astro/code.L_5ahX8g.svg`; the sample's code frame titled `custom.js`; sidebar link
  `href="/homepage/common"`.
- `npm run preview` (Astro 7's preview runs as a background server; `astro preview stop` stops it):
  200 for `/`, `/homepage/common`, `/enc/code.svg`, `/enc/favicon.ico`, `/enc/favicon.svg`,
  `/enc/favicon-96x96.png`, `/enc/apple-touch-icon.png`, `/enc/site.webmanifest`,
  `/pagefind/pagefind.js`; `/homepage/common/` 404s, as G8 found. Search for `replaceAllText` in
  the search dialog lists `/homepage/common` (Starlight strips the trailing slash Pagefind's own
  URL carries).
- `git status --ignored`: the 8 decrypted files show only as ignored; nothing untracked.
- D4 screenshots (dark mode, set with the theme selector; desktop 1280 px and narrow 390 px), in the
  worker's worktree, `.tmp/d4/`: `home-desktop.png`, `home-narrow.png`, `common-desktop.png`,
  `common-narrow.png`, `search-desktop.png`.

**Found for the D4 question:** the logo is black line art, which the old site tinted with a CSS
filter (`.logo { filter: invert(0.5) sepia(1) saturate(5) hue-rotate(175deg) }`, in the removed
`src/app/styles.css`); with no custom CSS it is barely visible on Starlight's dark header. The old
site also coloured its headings green. Both are left to the owner's D4 answer.

## Phase 2 — Content move

**Goal:** Every page and image in the Starlight site, at the same URL (D2).

**Build:**

- `git mv src/content/<topic> src/content/docs/<topic>` for every topic and `src/content/index.mdx`
  (keeping each file's history), keeping the folder layout and file names, so each URL stays the
  same. Images move with their pages (`img/` folders) and stay relative. Remove Phase 1's sample
  page.
- Frontmatter as G2 mapped it: each page's `# H1` becomes its `title` and leaves the body;
  `sidebar.label` where the live sidebar label differs (the five pages G2 lists); `asIndexPage`,
  `tags` and `git_link` dropped. Code blocks as G4 found: `filename="…"` becomes `title="…"` (28
  fences), and `sanitize_button`'s `/your-domain-here\\.example/` becomes the string marker
  `"your-domain-here\\.example"`.
- The sidebar G3 tested: `home`, then the Homepage, Mac and NEXT.js groups with autogenerated
  items, `scanner` as a link, and the Uptime Kuma group (the live order is alphabetical by folder,
  so `scanner` sits between NEXT.js and Uptime Kuma; G3's list had it last).
- GitHub-style alerts (`> [!NOTE]`, `> [!WARNING]`, `> [!CAUTION]`), which Nextra rendered as
  callouts and Phase 0 did not list, become Starlight asides: NOTE → `:::note`, WARNING →
  `:::caution`, CAUTION → `:::danger` (6 alerts on 6 pages).
- Internal links as G8 settled: with no trailing slash, every relative link (`./common`, `./img/…`;
  about 18 across `homepage/`, `scanner/` and `uptime_kuma/`) stays as written and resolves to the
  same target as on the live site; the images are served hashed from `/_astro/`, as Nextra's were.
- `/nextjs/*` moves as it is here; Phase 4 moves it to its new section (D3).
- Write the URL list (every current path, from `main`'s `src/content/`) into the completion log and
  check each against the preview build. ⛔ A path that can't stay without real work: stop,
  `decision add CW-1 --phase 2 paused …`, and hand back (D2).

**Acceptance criteria:** `npm run build` succeeds with no broken-link or frontmatter error; every
path in the URL list returns its page in `npm run preview`, and every internal link on a rendered
page opens its target; search finds a phrase from each section; spot screenshots of one page per
section beside the live site.

**Completion log** — _status: ✅ done_

Done 2026-12-10 (ATR-737) on `cw-1-p2`, off `dev`. Every page and image of `main`'s
`src/content/` is in the Starlight site at its old path.

- **Moved:** Phase 1's placeholder `index.mdx` and sample `homepage/common.mdx` removed in their
  own commit, then `git mv src/content/{homepage,mac,nextjs,scanner,uptime_kuma,index.mdx}
  src/content/docs/` as pure renames (32 files, 0 lines changed), so `git log --follow` keeps
  each file's history. Folder layout, file names and `img/` folders unchanged.
- **Converted** by a script (`.tmp/cw-1-p2/convert.py`, not committed), all 17 pages: `title` ←
  the `# H1` (removed from the body; `# ` lines inside code fences left alone); `sidebar.label`
  on exactly G2's five pages (`index` "home", `custom_themes` "Custom Themes", `favorites_bar`
  "Favorites Bar", `using_markdown` "Using Markdown", `iframe_support` "iFrame Support");
  `asIndexPage`, `tags`, `git_link` dropped. 28 `filename="…"` fences → `title="…"` (the two
  other `filename=` hits are shell code in `encrypted_git_files`, untouched);
  `sanitize_button`'s marker → `"your-domain-here\\.example"`.
- **Not in Phase 0, fixed here** (Build updated): 6 GitHub-style alerts rendered as literal
  `[!CAUTION]` blockquotes, where Nextra drew callouts; converted to Starlight asides (4 ×
  `:::note`, `scanner` WARNING → `:::caution`, `iframe_support` CAUTION → `:::danger`, red like
  the live one). No other Nextra-only syntax: no `import`/`export`, JSX components or `<details>`.
- **Sidebar** (`astro.config.mjs`): home, Homepage, Mac, NEXT.js, `scanner`, Uptime Kuma. G3's
  list put `scanner` last; the live site has it between NEXT.js and Uptime Kuma, so it is there
  (Build updated). As D4/G3 accepted, each folder's index page is the first entry in its group.
- **Relative links** left as written (G8). A difference from the H1-only pages: Starlight's
  `title` is also the browser tab title, so `iframe_support`'s tab reads "Status in an iFrame"
  (was "iFrame Support") and `favorites_bar`'s/`using_markdown`'s likewise take their H1.

**URL list** (every `.mdx` path in `main`'s `src/content/`, 17), each 200 in `npm run preview`
with its H1: `/`, `/homepage`, `/homepage/common`, `/homepage/custom_themes`,
`/homepage/external_ip`, `/homepage/favorites_bar`, `/homepage/round_ms`,
`/homepage/sanitize_button`, `/homepage/syncthing_widgets`, `/homepage/using_markdown`,
`/mac/dvd`, `/nextjs`, `/nextjs/encrypted_git_files`, `/nextjs/favicon`, `/scanner`,
`/uptime_kuma`, `/uptime_kuma/iframe_support`. **Since Phase 4** (D3), the three `/nextjs` rows
redirect to `/site`, `/site/encrypted_git_files` and `/site/favicon`, which take their place.

**Evidence:**

- `npm ci` decrypts the 8 `public/enc/*.enc` (ignored, nothing untracked). `npm run build`:
  `18 page(s) built` (17 + 404), `[starlight:pagefind] Found 18 HTML files`; no broken-link or
  frontmatter error; only Phase 1's two harmless warnings (no `i18n` collection, no custom 404).
- `.tmp/cw-1-p2/check-urls.sh` against the preview: the 17 paths 200; every `href`/`src` starting
  `/` on every page (sidebar, page links, `/_astro/` images, `/enc/` icons) 200; the four
  relative `./common` links (`external_ip`, `favorites_bar`, `sanitize_button`,
  `using_markdown`) resolve to `/homepage/common`, 200. `fail=0`.
- Images: 15 distinct page images served as `/_astro/*.webp`, all 200, plus the logo SVG.
  Code frames: all 28 titled fences carry their title; `sanitize_button` has 1 `<mark>` on
  `your-domain-here\.example`; tables on `round_ms` and `custom_themes` render.
- Search (Pagefind API in the preview): "3D printing" → `/`; "replaceAllText" →
  `/homepage/external_ip`, `/homepage/sanitize_button`, `/homepage/common`; "makehybrid" →
  `/mac/dvd`; "realfavicongenerator" → `/nextjs/favicon`; "scanbd" → `/scanner`;
  "sub_filter_once" → `/uptime_kuma/iframe_support`.
- Screenshots, dark mode, 1280 px, preview beside the live site, one page per section, in the
  worker's worktree, `.tmp/cw-1-p2/shots/`: `home`, `homepage_sanitize_button`, `mac_dvd`,
  `nextjs_encrypted_git_files`, `scanner`, `uptime_kuma_iframe_support` (each `-starlight.png`
  and `-live.png`), plus `round_ms-starlight.png`. Content, images, code titles and callouts
  match; the differences are D6's styling (CW-3) and the index-page-in-group sidebar (D4).

## Phase 3 — Dependencies

**Goal:** Every dependency at its current release, and nothing left that only Nextra needed.

**Build:**

- `astro`, `@astrojs/starlight`, `@vercel/analytics` (2.x), `@types/node` (the current LTS major),
  `typescript`, and the lint setup (eslint 10 with an Astro plugin, or none: say which in the log),
  each at its latest release; `npm audit` clean.
- No `overrides` (the `zod` pin was Nextra's), no `pagefind` devDependency and no `postbuild`:
  search is Starlight's (G5).
- Confirm against Phase 1's removal list that no Next, React or Nextra package or file is left, and
  `package-lock.json` holds none.
- D7 (B): commit a `vercel.json` with `"framework": "astro"`, `"buildCommand": "npm run build"`,
  `"outputDirectory": "dist"` and `"trailingSlash": false`, so a `dev` push from now on builds as
  Astro whatever the project's preset and build overrides say (G6, G8). Phase 4 adds its
  `/nextjs/*` redirects to it; Phase 5 only checks it.

- `npm audit`: Phase 0 found 6 moderate advisories from `css-what` 7.0.0 under `astro` → `svgo`
  4.1.0 (fixed in `css-what` 8.1.0, not yet taken by `svgo`). If they remain, ⛔ add no override on
  your own: `decision add CW-1 --phase 3 paused "…"` (accept them, or an `overrides` entry for
  `css-what`) and hand back.

**Acceptance criteria:** `npm outdated` lists nothing; `npm audit` reports 0 vulnerabilities, or
the owner has ruled on what remains; `npm run lint` (if kept) passes; the build and the Phase 2 URL
list still pass; `vercel.json` is valid against Vercel's schema and names the Astro framework.

**Completion log** — _status: ✅ done_

Worked 2026-12-11 (ATR-751) on `cw-1-p3`, off `dev`. Every dependency is at its latest release and
`vercel.json` builds `dev` as Astro (D7). The 6 `css-what` advisories Phase 0 found remain; the
phase paused on D8, and the owner ruled A: accept them, no override. Closed 2026-12-11 (ATR-752)
after re-running the checks below on that ruling.

- **Bumped** (npm registry, 2026-12-11): `astro` 7.5.0 → 7.5.1 and `@astrojs/starlight` 0.43.2 →
  0.43.3 (pinned exact, as Phase 1 did); `@vercel/analytics` 2.0.1 (already latest); `sharp`
  ^0.35.6 (0.35.6 installed, latest); `@types/node` ^22 → ^26.6.12 (Node 26 "Lithium" is the
  current LTS, per `nodejs.org/dist/index.json`; Vercel builds on 26.x by default, G6);
  `typescript` ^5 → ^7.0.2 (the native compiler; the lockfile gains its 20 optional
  `@typescript/typescript-<platform>` binaries). `npx tsc --noEmit` passes with Astro's strict
  tsconfig on TypeScript 7.0.2.
- **Lint: none.** `npm run lint` stays removed (Phase 1). eslint 10 can lint `.astro` files with
  `eslint-plugin-astro` 3.2.3, but this repo's `.ts` file and TypeScript frontmatter need
  `typescript-eslint`, whose latest (8.75.0) peers `typescript` `<6.1.0`: it can't sit beside
  TypeScript 7, and the code to lint is three small files (`astro.config.mjs`,
  `src/content.config.ts`, `src/components/Head.astro`). `tsc --noEmit` is the type check.
  Phase 4's docs drop `npm run lint`.
- **No overrides, no `pagefind` devDependency, no `postbuild`** in `package.json` (G5). `pagefind`
  1.6.0 and `zod` 4.6.7 stay transitive only (Starlight's and Astro's), as Phase 1 found.
- **Nothing of Next, React or Nextra left:** none of Phase 1's removed files exists (`ls` of each),
  and `package-lock.json` has no `next`, `nextra*`, `react*`, `@types/react*`, `eslint-config-next`
  or `eslint` entry; its only `next` text is `@vercel/analytics`'s optional `next` peer, not
  installed.
- **`vercel.json` (D7 B):** `"framework": "astro"`, `"buildCommand": "npm run build"`,
  `"outputDirectory": "dist"`, `"trailingSlash": false`, with `$schema`
  `https://openapi.vercel.sh/vercel.json` (each key is in the schema, and `astro` is in its
  `framework` enum). Phase 4 adds the `/nextjs/*` redirects; Phase 5's Build and Phase 4's D3
  bullet now say so. `AGENTS.md`'s DEV bullet, which said a `dev` Preview fails until
  `vercel.json` names Astro, now says it does. Not deployed: no push.

**Evidence:**

- `npm outdated`: empty (exit 0). A bare `npm install` decrypts the 8 `public/enc/*.enc` (ignored;
  `git status --ignored` shows nothing untracked). npm 11.19's `install-scripts` gate lists only
  `fsevents` (an optional macOS watcher; nothing in the build needs its script).
- `npm run build`: `18 page(s) built`, `[starlight:pagefind] Found 18 HTML files`, sitemap
  written; search index `page_count` 17.
- `npm run preview` with `.tmp/cw-1-p3/check-urls.sh`: the 17 paths of Phase 2's URL list 200
  with their H1s, every root-relative `href`/`src` on them (47 distinct) 200, and the four
  `./common` links resolve to `/homepage/common`, 200: `fail=0`. The head carries the
  `@vercel/analytics` 2.0.1 script and the logo `/_astro/code.L_5ahX8g.svg`.
- `npm audit`: 6 moderate, all `css-what` 7.0.0 (GHSA-4x64-245j-54h4, GHSA-2xp8-p559-r942,
  GHSA-9j36-46c5-8qff) under `svgo` 4.1.0 (still its latest; it asks `css-what` ^7 and
  `css-select` ^6) under `astro`. Astro loads `svgo` only through `svgoOptimizer`, which a config
  must opt into (`astro/dist/assets/svg/svgo.js`, a dynamic `import("svgo")`), and this site's
  config doesn't: the build never runs it. A throwaway test, reverted, of `"overrides":
  { "css-what": "8.1.0" }`: `npm audit` 0 vulnerabilities, and `svgo`'s `optimize` runs on the
  logo with `css-what` 8.1.0. The owner ruled D8 A: accepted, no override.
- **Re-run on closing (ATR-752):** `npm outdated` empty (exit 0); `npm audit` the same 6 moderate
  (`css-what`, `css-select`, `svgo`, `astro`, `@astrojs/mdx`, `@astrojs/starlight`: the one
  `css-what` chain), as ruled; `npx tsc --noEmit` passes; `npm run build` `18 page(s) built`;
  `check-urls.sh` against `astro preview`: `pages=17 distinct_links=47 fail=0`.

## Phase 4 — Docs

**Goal:** Every doc describes the Astro site.

**Build:**

- The README: what the site is, the commands, encrypted files, search, the deploy, and the Gitleaks
  hook section kept as it is, in place of the `create-next-app` boilerplate.
- `AGENTS.md`: rewrite "The site" and "Commands" for Astro + Starlight (the pages under
  `src/content/docs/`, Starlight's search, `npm run preview`), and drop "Pinned for Nextra".
  Check `.claude/rules/`, `docs/` and `CLAUDE.md` for other Next or Nextra references.
- D3: move the site's own build notes (`nextjs/index.mdx`, `nextjs/favicon.mdx`,
  `nextjs/encrypted_git_files.mdx`) to a "This site" section at `/site/`, rewritten for the Astro
  setup, with a redirect from each old `/nextjs/…` path to its new one, served as G8 found: an Astro
  `redirects` entry each (a meta-refresh page, for `npm run preview`), and the matching
  `vercel.json` `redirects` (308s on Vercel), added to the `vercel.json` Phase 3 committed (D7). In
  `astro.config.mjs`, the hand-written sidebar's NEXT.js group (G3) becomes
  `{ label: 'This site', items: [{ autogenerate: { directory: 'site' } }] }`: Starlight's
  autogenerate reads only the directory named, so the old entry would leave the group empty. These
  are the only redirects (D2). Update the URL list in Phase 2's log: the three old paths now
  redirect.

**Acceptance criteria:** no doc or page names Next.js, Nextra or `build-search-index.sh` except as
history; the rewritten pages build and render; each old `/nextjs/…` path redirects to its new page
in `npm run preview`; the sidebar's "This site" group lists the three pages and each link opens
its page, with no NEXT.js group left; `index check` passes.

**Completion log** — _status: ✅ done_

Done 2026-12-11 (ATR-755) on `cw-1-p4`, off `dev`. Every doc describes the Astro site, and the
site's own notes are at `/site/`, with the old `/nextjs/…` paths redirecting.

- **README:** the `create-next-app` boilerplate is gone; it now covers what the site is, the
  commands (with Node's minimum and `npx tsc --noEmit`), pages and the sidebar, encrypted files,
  search, the deploy (`vercel.json`, the redirects, `dev` → `main`), and keeps the Gitleaks hook
  section word for word.
- **`AGENTS.md`:** "The site" and "Commands" rewritten for Astro + Starlight (pages under
  `src/content/docs/`, `astro.config.mjs`'s sidebar, `Head.astro`, Starlight's search,
  `npm run preview`, the type check in place of `npm run lint`); "Pinned for Nextra" dropped; a
  **Redirects** bullet says the `/nextjs/*` redirects live in both `astro.config.mjs` and
  `vercel.json`. The Deploy bullet says `main` keeps the Nextra site until the first release.
- **Other docs:** `.claude/rules/`, `CLAUDE.md` and `docs/` checked: their only Next or Nextra
  mentions are history (this plan, the CW-1 and CW-3 proposals, the index's description of this
  plan), left as they are.
- **D3:** `git mv src/content/docs/nextjs src/content/docs/site` as a pure rename (3 files, 0
  lines), then the pages rewritten: `index.mdx` is "This site" (Astro, Starlight, Vercel; pages,
  search, encrypted files, favicons; the commands), `favicon.mdx` shows Starlight's `favicon` and
  `head` config, and `encrypted_git_files.mdx` gains how the key is found, what `.gitignore`
  keeps out, how Astro serves `/enc/` and imports the logo, and how to add a file. The two
  scripts it quotes still match `encrypt-files.sh` and `decrypt-files.sh`. Links between the
  three pages are root-relative (`/site/…`): from the bare `/site`, `./favicon` would resolve to
  `/favicon`.
- **Redirects:** `astro.config.mjs` `redirects` for `/nextjs`, `/nextjs/encrypted_git_files` and
  `/nextjs/favicon` (meta-refresh pages, `noindex`, canonical to the new page), and the same three
  in `vercel.json` `redirects` (308s on Vercel; `permanent` defaults to true). `vercel.json`
  checked against `https://openapi.vercel.sh/vercel.json`: no unknown key, and each redirect has
  the required `source` and `destination`.
- **Sidebar:** the NEXT.js group is replaced by `{ label: 'This site', items: [{ autogenerate:
  { directory: 'site' } }] }`, placed between `scanner` and Uptime Kuma to keep the folders'
  alphabetical order.
- **URL list:** Phase 2's three `/nextjs` rows now redirect (noted in Phase 2's log); the list
  Phase 5 checks is the 14 kept paths, `/site`, `/site/encrypted_git_files` and `/site/favicon`,
  plus the three redirects.

**Evidence:**

- `npm ci` decrypts the 8 `public/enc/*.enc` (shown only as ignored). `npm run build`:
  `18 page(s) built`, the three `/nextjs/…/index.html` redirect pages written, `[starlight:pagefind]
  Found 21 HTML files` with the index's `page_count` 17 (the redirect pages aren't indexed), no
  warning. `npx tsc --noEmit` passes (after a build, which generates `.astro/` types).
- `.tmp/cw-1-p4/check-urls.sh` against `npm run preview`: the 17 paths 200 with their H1s; each
  `/nextjs…` path serves a `0;url=/site…` refresh to a target that 200s; the home page's sidebar has
  no `NEXT.js`, and its groups are Homepage, Mac, This site, Uptime Kuma, with This site listing
  `/site`, `/site/encrypted_git_files` and `/site/favicon`; every root-relative `href`/`src` on the
  17 pages (47 distinct) 200: `fail=0`.
- In a browser on the preview, `/nextjs/favicon` lands on `/site/favicon`; screenshot of `/site`
  with the sidebar, in the worker's worktree, `.tmp/cw-1-p4/site-index.png`.
- `grep -rniE "next\.?js|nextra|build-search-index"` outside `node_modules`, `dist` and `.tmp`:
  only history (as above) and the `/nextjs` redirect paths. `index check`: pass.

## Phase 5 — Release-ready on `dev`

**Goal:** `dev` holds the complete converted site, configured to build as Astro on Vercel and
checked locally end to end, ready for the owner's next release.

**Build:**

- Check the `vercel.json` Phase 3 committed (D7): `"framework": "astro"`, `"buildCommand": "npm run
  build"`, `"outputDirectory": "dist"`, `"trailingSlash": false`, and Phase 4's `/nextjs/*`
  redirects, so `dev` builds as Astro whatever the project's preset and build overrides say (G6,
  G8).
- Check the result locally (D5): from a clean install (`npm ci`, which decrypts `public/enc`),
  `npm run build` and `npm run preview`, covering every path in the URL list, internal links, the
  `/nextjs/*` redirects, search, the encrypted images and logo, and the Analytics script in the
  page head.
- Close CW-1: the proposal's frontmatter becomes `status: fixed`, then `index generate`; the status
  line and the queue row go ✅. The phase hands back on that evidence, and the Director merges it
  into `dev`.

**Acceptance criteria:** the hand-back's evidence covers every path in the URL list, internal
links, the redirects, search, the encrypted images and the Analytics script; `dev` has no Next or
Nextra file or package; `npm audit` clean, or as the owner ruled in Phase 3; `vercel.json` names
the Astro framework; the proposal is `status: fixed`.

**Completion log** — _status: ✅ done_

Done 2026-12-11 (ATR-756) on `cw-1-p5`, off `dev`. `dev` holds the complete converted site,
configured to build as Astro on Vercel and checked locally end to end; CW-1 is closed. Nothing
pushed or deployed: the release is the owner's `dev` → `main` pull request
([Release notes for the owner](#release-notes-for-the-owner)).

- **`vercel.json`** (D7, as Phases 3 and 4 committed it), unchanged: `"framework": "astro"`,
  `"buildCommand": "npm run build"`, `"outputDirectory": "dist"`, `"trailingSlash": false`, and
  the three `/nextjs/*` → `/site/*` `redirects`, with the `$schema` line.
- **Closed CW-1:** the proposal's frontmatter is `status: fixed` with `atr: [ATR-756]` (added after the codex review); `index generate` (up to date, no
  ticket sections to change); the docs index lists the plan as Done and the proposal as fixed;
  the status line and the queue row are ✅. CW-2's and CW-3's Notes still read "Blocked: CW-1",
  left to the Director or the owner once this merges (a worker updates only its own row).

**Evidence** (scripts and output in the worker's worktree, `.tmp/cw-1-p5/`):

- Clean install: `npm ci` decrypts the 8 `public/enc/*.enc`. `npm run build`: `18 page(s) built`,
  `[starlight:pagefind] Found 21 HTML files`, 15 images optimised to `/_astro/*.webp`, sitemap
  written; no warning or error (`grep -iE "warn|error"` on the build output: nothing).
- `npm run preview -- --port 4335` with `check.sh` (`check.log`), `fail=0`:
  - **URL list:** the 17 paths (`/`, the 9 `/homepage…`, `/mac/dvd`, `/scanner`, `/site`,
    `/site/encrypted_git_files`, `/site/favicon`, `/uptime_kuma`, `/uptime_kuma/iframe_support`)
    each 200 with its H1.
  - **Redirects:** `/nextjs`, `/nextjs/encrypted_git_files` and `/nextjs/favicon` each serve a
    refresh to their `/site…` page, which 200s; in a browser, `/nextjs/favicon` lands on
    `/site/favicon`. A trailing slash 404s in the preview, as G8 found.
  - **Internal links:** every root-relative `href`/`src` on the 17 pages, 47 distinct (sidebar,
    page links, `/_astro/` images and scripts, `/enc/` icons), 200; the four relative `./common`
    links (`external_ip`, `favorites_bar`, `sanitize_button`, `using_markdown`) resolve to
    `/homepage/common`.
  - **Encrypted files and logo:** the 8 `/enc/*` files 200 with their types (`image/svg+xml`,
    `image/x-icon`, `image/png`, `application/manifest+json`); the header logo is
    `/_astro/code.L_5ahX8g.svg`, imported from the decrypted `code.svg`. In a browser, every image
    on `/homepage/syncthing_widgets` (logo and page image) loads (`naturalWidth > 0`).
  - **Analytics:** all 17 pages carry `<vercel-analytics>` and the `@vercel/analytics` 2.0.1 module
    script inside `<head>`.
- **Search** in the browser on the preview (Pagefind API): "3D printing" → `/`; "replaceAllText" →
  `external_ip`, `sanitize_button`, `common`; "makehybrid" → `/mac/dvd`; "realfavicongenerator" →
  `/site/favicon`; "scanbd" → `/scanner`; "sub_filter_once" → `/uptime_kuma/iframe_support`;
  "IMAGE_ENC_KEY" → `/site/encrypted_git_files`, `/site`. Through Starlight's search dialog,
  "scanbd" lists `/scanner` and two of its headings, with no trailing slash
  (`search-dialog.png`).
- **No Next or Nextra:** no tracked Next or Nextra file (`git ls-files`); `npm ls next nextra`
  empty; the lockfile's only `next` text is `@vercel/analytics`'s optional peer. `git grep` for
  Next.js, Nextra or `build-search-index` finds only history (this plan, the proposals, the
  index, `site/index.mdx`'s "until December 2026" line, code comments) and the `/nextjs`
  redirect paths.
- **`npm audit`:** the same 6 moderate `css-what` advisories, accepted by D8 (A).
- `npx tsc --noEmit` passes; `index check` and `queue check` pass.

## Release notes for the owner

Not a phase: what the first release after CW-1 (the `dev` → `main` pull request, on the owner's
word) must watch, because only a live deploy proves it.

- **Before:** the full LOCAL check on `dev`, as Phase 5 ran it. `vercel.json` sets the framework
  for the build, so switching the project's preset to Astro in Vercel's dashboard is optional; if
  the owner switches it, do it just before the release merge, since `main` still builds Nextra.
- **After the merge deploys, check PROD (read-only):** every path in the URL list served at the
  bare path from `dist/<path>/index.html`, with a trailing slash 308-redirecting to it (the docs
  don't say so outright, G8); internal links; the `/nextjs/*` redirects (308s); search; the
  encrypted images and logo; and Analytics receiving page views with no adapter (G6: Vercel's
  docs disagree on it).
- **Rollback:** if the preset was switched, set it (and any build setting changed) back to
  Next.js first; then revert the release merge on `main` and push the revert, so Vercel builds the
  Nextra site again. If a deployment ran before the preset was restored, redeploy the revert once
  it is. Then merge `main` back into `dev`, as for a hotfix, and fix forward on `dev`.

## Decisions

<!-- One `### D<n>: <question>` entry per question the owner owes, made with `decision add`
     and ruled with `decision rule` (the `decision` skill). -->

### D1: Where is the Astro site built until cut-over: in an astro/ folder beside Nextra, or in place on one long-lived branch?
**Status:** ✅ overturned · for phases 1, 2, 3 and 4
**Options:** A: astro/ folder on main, each phase merges, Nextra keeps deploying · B: replace in place on one branch that merges only at cut-over **Recommend:** A, because main deploys on every push: A lets each phase merge and be checked on its own while the live site stays on Nextra; B leaves five phases of work unmerged on one branch
**Ruling** (operator, relayed by the Director, 2026-12-10): "1. B" → one long-lived branch (cw-1-astro) replaces Nextra in place and merges into main only at the cut-over; Phases 1–5 rewritten for it

**Superseded in part** (2026-12-10): the owner's change that day ("Setup a `dev` branch like the other repos use, and set it as the integration branch. This ticket no longer includes prod deployment") replaced the `cw-1-astro` branch with `dev`; phases merge into `dev`, and there is no cut-over merge. Not re-ruled.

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

**Superseded in part** (2026-12-10): the owner's change that day ("This ticket no longer includes prod deployment") took the cut-over out of CW-1: Phase 5 ends with the local check on `dev`, and the preset switch, merge, push and live checks belong to a release ([Release notes for the owner](#release-notes-for-the-owner)). Not re-ruled.

### D6: Is Starlight's default dark theme right to build on? Screenshots of the placeholder home page and the sample page (homepage/common), dark mode, desktop and 390 px, are in the hand-back; preview it with npm run preview in the cw-1-astro worktree. Starlight's theme selector starts on Auto (the OS's choice), with no setting to start dark: a forced-dark default needs a small override. With no custom CSS the black line-art logo is barely visible on the dark header (the old site tinted it with a CSS filter), and headings are white, not the old green.
**Status:** ✅ answered · for phase 2
**Options:** A: build on it as is · B: restyle first (a new ticket) · C: build on it, plus two small tweaks in Phase 2: force dark by default and tint the logo as the old site did **Recommend:** A, because it is the least to keep current, the point of the move, and D4 already ruled restyling a later ticket; if the near-invisible logo or the Auto theme bothers you, C fixes just those two with a few lines
**Ruling** (operator, relayed by the Director, 2026-12-10): "I'm not a fan of the default styling, but it's good enough for this ticket to do the conversion." → build on Starlight's default dark theme for the conversion; styling moves to the new theming ticket

### D7: When should dev build as Astro on Vercel? vercel.json (framework astro, npm run build, dist, trailingSlash false) is Phase 5's step, so until then a dev push (only on your go-ahead) makes a Vercel Preview with the project's Next.js preset, which fails for the Astro site. vercel.json lives on dev only, so main keeps building Nextra either way. A Preview build also runs postinstall's decrypt, so it needs IMAGE_ENC_KEY set for Vercel's Preview environment (not checked). A stable Preview branch domain for dev (as your other repos have: dev.<site>) is your option, separate from this.
**Status:** ✅ answered · for phase 3
**Options:** A: keep vercel.json in Phase 5; no dev Preview builds until then · B: move the vercel.json step into Phase 3, so a dev push from then on builds a working Preview; Phase 4 adds its /nextjs/* redirects there and Phase 5 only checks it · C: B, plus you add a dev Preview branch domain in Vercel (your step, outside CW-1) **Recommend:** B, because it is the same few lines moved earlier, touches nothing main deploys, and lets you push dev and look at a real Vercel build whenever you want; C if you want a stable DEV address like your other repos
**Ruling** (operator, relayed by the Director, 2026-12-11): "D7 B" → Phase 3 adds vercel.json (framework astro, npm run build, dist, trailingSlash false); Phase 4 adds its /nextjs/* redirects there; Phase 5 only checks it. Owner confirms IMAGE_ENC_KEY is set in all Vercel environments.

### D8: npm audit still reports 6 moderate advisories, all css-what 7.0.0 (GHSA-4x64-245j-54h4, GHSA-2xp8-p559-r942, GHSA-9j36-46c5-8qff) under svgo 4.1.0 (its latest) under astro 7.5.1. Astro loads svgo only when a config opts into svgoOptimizer, which this site's doesn't, so the build never runs it. Accept them, or add an overrides entry for css-what?
**Status:** ✅ confirmed · phase 3 · risk shared · rework S
**Options:** A: accept the 6 advisories; no override, and Phase 3 closes with npm audit as is · B: add "overrides": { "css-what": "8.1.0" } to package.json (tested, reverted: npm audit 0, svgo optimize runs with it); drop it once svgo takes css-what 8 **Recommend:** A, because the vulnerable code never runs in this build (svgo is opt-in and unused), and an override is the kind of pin this move set out to remove (the zod one); B if you want npm audit at 0
**Stopped at:** every Phase 3 step and check done except npm audit; done so far: aef0571, 5e022e2, c1ac8c7
**Ruling** (operator, relayed by the Director, 2026-12-11): "D8 A."
