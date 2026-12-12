---
id: CW-1
type: proposal
status: fixed
plan: docs/plans/astro-starlight-migration-plan.md
atr: [ATR-756]
description: "**CW-1.** Read before changing the site's framework, its dependencies or the docs that describe the build"
---

# Proposal: Move the site from Nextra to Astro + Starlight

**Filed:** 2026-12-10, on the owner's request that day: "drop Nextra for Astro + Starlight,
bringing all dependencies up to date, updating all documentation".

## Problem

The site runs on Nextra 4 (`nextra`, `nextra-theme-docs` 4.6.1) on Next.js 16. Keeping it current
has become work that only Nextra needs:

- **A held dependency pin.** `package.json` overrides `zod` to 4.3.6: zod 4.4 and later reject
  `nextra-theme-docs` 4.6.1's Layout props, so every page fails to prerender. The pin also holds
  zod below the 4.6.6 fix for GHSA-mrhx-c7xc-m3w5 (low risk here, but it stays until Nextra ships a
  fix).
- **Held majors.** The 2026-12-10 dependency update (commit `d96d903`) stopped at the critical
  audit fixes and skipped `@vercel/analytics` 2, `@types/node` past 22, eslint 10 and TypeScript 7
  on the Nextra codebase, since the owner had decided to leave Nextra.
- **A search workaround.** `build-search-index.sh` hunts for Next's prerendered HTML, because
  Vercel's Next 16.5 build adapter moves it, then runs Pagefind over it as a `postbuild` step.
- **Stale docs.** The README is still `create-next-app` boilerplate, and the site's own notes
  section (`src/content/nextjs/`) describes the Next.js setup.

## Proposal

Rebuild the site on [Astro](https://astro.build) with the
[Starlight](https://starlight.astro.build) docs theme, keeping every page, image and URL:

- Move the MDX pages under `src/content/` (homepage, mac, nextjs, scanner, uptime_kuma) to
  Starlight's content collection, mapping Nextra's frontmatter (`asIndexPage`, `sidebarTitle`)
  and code-block `filename="…"` titles to Starlight's forms.
- Use Starlight's built-in Pagefind search in place of `build-search-index.sh` and the `pagefind`
  devDependency.
- Keep the encrypted files in `public/enc` (`encrypt-files.sh`, `decrypt-files.sh`, the
  `postinstall` and `encrypt` scripts), the logo, the favicons, Vercel Analytics and the Gitleaks
  pre-commit hook.
- Bring every dependency to its current release, the held majors included; drop the `zod`
  override and every Next, React and Nextra package the new site doesn't use.
- Update all documentation: the README, `AGENTS.md`, and the site's own notes pages that describe
  the build.

The plan is [astro-starlight-migration-plan.md](../plans/astro-starlight-migration-plan.md). Its
`## Decisions` section holds the owner's rulings of 2026-12-10: the new site replaces Nextra in place,
every URL stays except the `/nextjs/` notes (moved to a "This site" section, with redirects), and it
is built on Starlight's default dark theme (restyling is [CW-3](starlight-theming.md)).

**Scope changed 2026-12-10** (the owner: "Setup a `dev` branch like the other repos use, and set it
as the integration branch. This ticket no longer includes prod deployment"): the phases merge into
`dev`, and CW-1 ends when the converted site is complete and checked locally there. Deploying it is
a later `dev` → `main` release, on the owner's word
([Branches and releases](../../AGENTS.md#branches-and-releases)).
