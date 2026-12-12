---
id: CW-3
type: proposal
status: fixed
plan: docs/plans/starlight-theming-plan.md
atr: [ATR-761]
description: "**CW-3.** Read before restyling the Starlight site: logo contrast, starting dark, colours and accents"
---

# Proposal: Restyle the Astro + Starlight site away from the default theme

**Filed:** 2026-12-10, on the owner's request that day, ruling CW-1's D6: "I'm not a fan of the
default styling, but it's good enough for this ticket to do the conversion. … file a new ticket to
handl theming". **Blocked on [CW-1](../plans/astro-starlight-migration-plan.md)**, the move to
Astro + Starlight: CW-1 builds on Starlight's default dark theme, and this restyles the result.

## Problem

CW-1 converts the site with Starlight's default theme and no custom CSS (D4, D6), and the owner
doesn't like how it looks. From CW-1 Phase 1's D4 screenshots (home page and a sample page, dark
mode, desktop and 390 px; kept outside git):

- **The logo barely shows.** It is black line art (`public/enc/code.svg`) on Starlight's dark-grey
  header. The Nextra site tinted it with a CSS filter (`.logo { filter: invert(0.5) sepia(1)
  saturate(5) hue-rotate(175deg) }`, in the removed `src/app/styles.css`).
- **The theme starts on "Auto"** (the OS's choice), with no Starlight setting to start dark; the
  owner wants dark first. A forced-dark default needs a small override (a `ThemeProvider`
  component or a script in `head`), and the selector may stay or go.
- **Colours.** Starlight's default accent is a pale blue-lavender (the site title, the current
  sidebar entry, links); the Nextra site used green accents, and coloured its headings green.
  Headings are white now.

## Proposal

Restyle the Starlight site to the owner's taste, with as little custom code as keeps it current
(the point of CW-1): Starlight's CSS custom properties (`--sl-color-accent-*`, `--sl-color-*`) in
one `customCss` file, the logo tint, and a dark-first default. The code theme stays `dark-plus`
unless the owner says otherwise. Check every page type in dark mode (and light, if it stays) at
desktop and narrow widths, with screenshots beside the old site.

## Visual comparison (2026-12-11)

PROD (`www.chillweb.net`, Nextra on `main`) beside LOCAL (`npm run dev` on `dev` after CW-1),
dark, at 1440 and 390 px, on six pages: home, `/homepage`, `/homepage/common`, `/scanner`,
`/site/encrypted_git_files` (`/nextjs/…` on PROD) and `/mac/dvd`. Screenshots are kept outside
git, in `.tmp/cw3-shots/`. Colours were read from the computed styles.

| Element | PROD | LOCAL |
| --- | --- | --- |
| Page background | neutral near-black `#111` | blue-grey `#17181c` |
| Header and sidebar | same as the page, a 1 px border | lighter `#23262f` panels |
| Body text | `#e4e7ec` | dimmer `#c1c3c8` |
| H1 / H2 / H3 | green-500 `#22c55e` / emerald-500 `#10b981` (underlined) / teal-500 | white, larger (42 / 35 px) |
| Accent: current page, links, TOC | green; the current page is a dark-green fill with green text | lavender `#b3c7ff`; the current page is a solid lavender fill with dark text |
| Logo | tinted blue (CSS filter) | black, barely visible |
| Site title | white, 16 px | lavender, 24 px |
| Theme | starts dark, selector at the sidebar foot | starts Auto, selector in the header |
| Code blocks | black, file icon, copy button always shown | `#1e1e1e` (dark-plus), a tab frame |
| Content column | about 830 px | about 720 px |
| Sidebar group labels | normal weight | bold, larger |
| Folder index pages | the group label is the link | listed again as a child ("Homepage › Homepage", "This site › This site", "Uptime Kuma › Uptime Kuma") |
| "On this page" | hidden when a page has no headings | always shown, "Overview" only on home and Common Code |
| Breadcrumbs, last updated, edit link | shown | none |

### Recommendations

All but the last two are Starlight CSS custom properties or rules in one `customCss` file, plus
config; no new dependency.

1. **Bring back the old palette:** green accent (`--sl-color-accent-low/-/high` from Tailwind
   green 950/500/200), the green/emerald/teal headings, and the current sidebar entry as a dark
   green fill with green text rather than a solid block.
2. **Neutral greys:** page, header and sidebar on one `#111` background with `#262626` borders,
   dropping the blue cast; body text up to about `#e4e7ec`.
3. **Logo:** the old CSS filter on the header image; the encrypted SVG stays as it is.
4. **Site title:** white, at body size or a little over.
5. **Dark only:** force dark and remove the selector. Every screenshot on the site and the
   `dark-plus` code theme are dark, and a light theme doubles the QA. (Starlight component
   overrides of `ThemeProvider` and `ThemeSelect`: check in a Phase 0 spike.)
6. **Code blocks:** keep `dark-plus` and the Expressive Code frame; set the block background to
   match the page (black or `#111`).
7. **Folder index pages:** `sidebar: { label: 'Overview' }` in each folder's `index.mdx`, so the
   group reads "Homepage › Overview".
8. **"On this page" on a page with no headings:** `tableOfContents: false` in that page's
   frontmatter (home, Common Code).
9. Optional: widen the content column (`--sl-content-width`) towards PROD's, for the code-heavy
   pages; sidebar group labels at normal weight.
10. Not recommended: breadcrumbs (a plugin dependency; the sidebar already shows the place), and
    "last updated" or an edit link (Starlight has both as config, but PROD's were Nextra
    defaults, not a choice).

## Owner's answers (2026-12-11)

Asked with the comparison above, answered the same day; the plan is
[starlight-theming-plan](../plans/starlight-theming-plan.md).

- **Palette:** the old greens (recommendation 1, with 2 to 4: neutral greys, the logo's CSS tint,
  a white site title).
- **Theme:** dark only, the selector removed (recommendation 5).
- **Folder index pages:** labelled "Overview" in the sidebar (recommendation 7).
- **Extras:** a wider content column and the empty "On this page" hidden (recommendations 8 and
  9's first half), and "last updated" and an edit link added after all (recommendation 10 turned
  round). Sidebar group labels stay as Starlight has them; no breadcrumbs.
- **Last updated** (after the plan review): "dates should only change when content changes, not
  formatting". Starlight's git dates can't follow that (CW-1's conversion touched every page), so
  each page carries its date in frontmatter, seeded from its last content commit.
