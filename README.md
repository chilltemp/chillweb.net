# chillweb.net

The source of [www.chillweb.net](https://www.chillweb.net): public how-to notes on homelab services,
[Homepage](https://gethomepage.dev) widgets, Mac tips and this site's own build. It is an
[Astro](https://astro.build) site with the [Starlight](https://starlight.astro.build) docs theme,
built static and deployed on [Vercel](https://vercel.com). Its look (green on near-black, dark only)
is [`src/styles/custom.css`](src/styles/custom.css) and two small overrides in
[`src/components/`](src/components/): `ThemeProvider.astro` pins dark, `ThemeSelect.astro` hides
the selector.

## Commands

Needs Node 22.23.4 or later (Astro's minimum) and `IMAGE_ENC_KEY` (see
[Encrypted files](#encrypted-files)).

```bash
npm install        # install, then decrypt public/enc
npm run dev        # local dev server
npm run build      # static build into dist/, with the search index
npm run preview    # serve dist/ locally
npm run encrypt    # encrypt new files in public/enc
npx tsc --noEmit   # type check
```

## Pages

Pages are MDX files under [`src/content/docs/`](src/content/docs/), one folder per topic. A file's
path is its URL, with no trailing slash: `src/content/docs/homepage/common.mdx` is
`/homepage/common`, and a folder's `index.mdx` is the folder's page. Each page's frontmatter has a
`title`, which Starlight shows as the page heading. The sidebar is set in
[`astro.config.mjs`](astro.config.mjs): one entry per top-level folder, its pages listed
automatically, so a new folder needs a new entry there.

## Encrypted files

Licensed images and other files that may be served but not redistributed live in
[`public/enc/`](public/enc/) as `*.enc`, encrypted with the key in `IMAGE_ENC_KEY` (from the
environment, else the gitignored `.env.local`). `npm install`'s `postinstall` decrypts each one
beside itself (`decrypt-files.sh`), and `npm run encrypt` encrypts new ones (`encrypt-files.sh`).
Only the `.enc` files are committed. The build imports the decrypted logo, so install before you
build. More: [the site's own page on it](src/content/docs/site/encrypted_git_files.mdx).

## Search

Starlight's built-in [Pagefind](https://pagefind.app) search: `npm run build` writes the index
into `dist/`. There is nothing else to run.

## Deploy

Vercel builds and deploys every push to `main` as production. [`vercel.json`](vercel.json) sets
the Astro build (`npm run build` into `dist`), drops trailing slashes, and redirects the old
`/nextjs/*` pages to `/site/*`; [`astro.config.mjs`](astro.config.mjs) has the same redirects for
the local preview. Work lands on the `dev` branch first and reaches `main` in a release:
[Branches and releases](AGENTS.md#branches-and-releases).

## Secret-scanning pre-commit hook

`.githooks/pre-commit` runs [Gitleaks](https://github.com/gitleaks/gitleaks) on the staged changes and blocks a commit that holds a secret. It and `.gitleaks.toml` are copies; the masters live in the `network-config` repo. Change the master first, then copy it here.

- **Setup, once per clone:** `brew install gitleaks`, then `git config core.hooksPath .githooks`. The `prepare` script sets the same path on `npm install`, but install also runs the `postinstall` decrypt script, so set it by hand on a fresh clone. Before the first commit in a clone, check that `git config core.hooksPath` prints `.githooks`.
- ⛔ **Never skip or switch off the hook** (people and agents alike): no `--no-verify`, no `-n`, no unsetting `core.hooksPath`.
- A false positive gets an `[[allowlists]]` entry with a `description` in `.gitleaks.toml`, approved by the repo owner. Inline `gitleaks:allow` comments are ignored, and the hook refuses a commit while a `.gitleaksignore` exists.
