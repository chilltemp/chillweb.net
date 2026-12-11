---
id: CW-3
type: proposal
status: open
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

## Open questions

- Match the old site's green look, or a new palette? Which accent colour?
- Dark only (remove the theme selector), or dark by default with the selector kept?
- Tint the logo with CSS as before, or change the SVG itself (an encrypted file)?
- Anything else in the default look to change (fonts, header, sidebar, the right-hand
  "On this page" column)?
