# Project Guidelines

The core rules for every agent in this repo. They override generic defaults.

## The site

- `chillweb.net` is the owner's public how-to and notes site: homelab services, Homepage widgets, Mac
  tips, this site's own build. Everything in this repo is public.
- It is a [Nextra](https://nextra.site) 4 docs site (`nextra-theme-docs`) on Next.js 16 and React 19.
  The pages are MDX under [src/content/](src/content/), one folder per topic (most with an
  `index.mdx`);
  `src/app/[[...mdxPath]]/page.tsx` renders them, and [src/app/layout.tsx](src/app/layout.tsx) holds
  the navbar, footer, favicons and Vercel Analytics.
- **Encrypted files:** licensed images and other files that may be served but not redistributed live
  in [public/enc/](public/enc/) as `*.enc`, encrypted with `IMAGE_ENC_KEY` (from the environment or
  the gitignored `.env.local`). `npm install`'s `postinstall` runs `decrypt-files.sh ./public/enc`;
  `npm run encrypt` runs `encrypt-files.sh ./public/enc`. Only the `.enc` files are committed.
- **Search:** [Pagefind](https://pagefind.app). `npm run build`'s `postbuild` runs
  [build-search-index.sh](build-search-index.sh), which finds the prerendered HTML and writes the
  index to the gitignored `public/_pagefind/`.
- **Deploy:** Vercel builds and deploys every push to `main` (production). Work lands on `dev`
  first; see [Branches and releases](#branches-and-releases).
- **Pinned for Nextra:** `package.json` overrides `zod` to 4.3.6, because later zod rejects
  `nextra-theme-docs` 4.6.1's Layout props. The move off Nextra is planned as `CW-1`.

## Commands

```bash
npm install        # also decrypts public/enc (needs IMAGE_ENC_KEY)
npm run dev        # local dev server
npm run build      # next build, then the Pagefind index
npm run lint       # eslint
npm run encrypt    # encrypt new files in public/enc
```

- ⛔ No dependency change, build or deploy unless the task asks for it. A push to `main` is a
  production deploy: push only when the owner asks.
- A fresh clone runs `brew install gitleaks` and `git config core.hooksPath .githooks` once, then
  checks that `git config core.hooksPath` prints `.githooks` before its first commit
  ([README](README.md#secret-scanning-pre-commit-hook)).

<a id="branches-and-releases"></a>

## Branches and releases

| Name  | Where                                       | Branch           |
| ----- | ------------------------------------------- | ---------------- |
| LOCAL | `npm run build` + `npm run preview`         | a working branch |
| DEV   | none yet: a Vercel Preview of `dev` (below) | `dev`            |
| PROD  | `www.chillweb.net`                          | `main`           |

- **`dev` is the integration branch** (`"integrationBranch": "dev"` in `docs/tracker.json`). The
  main checkout sits on `dev`; `main` is never checked out for daily work. Workers branch from
  `dev` in their own Atrium worktrees, and a Director merges finished work into `dev` locally once
  its checks pass.
- **Page edits go to `dev`**, not `main`, like any other change: `dev` runs far ahead of `main`.
- ⛔ **Never push `dev` or `main` without the owner's go-ahead.** No database here: the only
  deployed state is what Vercel builds from a pushed branch.
- **Release:** periodic, on the owner's word: a GitHub pull request from `dev` to `main`. Merging
  it is the owner's call; on their word a Director may open and land it. Before it, a full LOCAL
  check on `dev` (clean `npm install`, `npm run build`, `npm run preview`); after it, a read-only
  PROD smoke check (pages, search, images, redirects) before calling it shipped.
- **Hotfix:** branch off `main`, pull request to `main`, then merge `main` back into `dev`.
- **DEV:** a pushed `dev` builds as a Vercel Preview deployment on its own `*.vercel.app` host.
  A stable Preview branch domain for `dev` (as the owner's other repos have) is the owner's option,
  not set up; after a `dev` push, smoke-check that Preview. `dev`'s `vercel.json` names Astro, so a
  `dev` Preview builds the Astro site whatever the project's preset says (CW-1 D7).

## Collaboration

- Ask when requirements are ambiguous; with several valid approaches, offer short options.
- **Plan first** for non-trivial work (3+ steps, a dependency change, anything touching the build
  or the deploy): file it and write a plan ([planning rules](.claude/rules/planning.md)).
- **Scratch goes in `.tmp/`** (gitignored): briefs, downloads, previews. Give each download its own
  empty folder there. Anything worth keeping moves into a real doc.
- **Evidence before done:** command output, a local build or a screenshot, not an assertion.
- Keep instructions, plans and findings in repo files, not in agent memory: other agents read the
  repo, not your memory.

## Docs and the queue

- [docs/index.md](docs/index.md): one bullet per doc in `docs/`. [docs/tracker.json](docs/tracker.json)
  configures the shared tracker skills.
- **The queue:** [docs/proposals/_implementation-order.md](docs/proposals/_implementation-order.md)
  is the to-do list; ids are `CW-<n>`. Proposals, plans, bugs and tech debt live under `docs/`, and
  their rules are in [.claude/rules/planning.md](.claude/rules/planning.md).
- <a id="commit-to-main"></a>**Commit on `dev`** (the integration branch), only when the owner
  asks; pushing needs its own ask ([Branches and releases](#branches-and-releases)). Every commit message made for an Atrium card names it (`ATR-<n>`).
  - Exception: a Director's worker commits on its own worktree branch, as
    [Director runs](.claude/rules/tracker-verbs.md#plans) says.
- ⛔ **Wrong session:** an id with another repo's prefix, or one not in this repo's queue, means the
  wrong session. Stop and say so; never look for a near match.
  - Opening a doc with `open-ticket` is not working it: `open <id>` runs that skill for any tracked
    repo's id.
- `presentations/`, when present, is the owner's uncommitted talk material: ⛔ don't commit, move or
  edit it unless a task names it.

## Secrets

- ⛔ No secret value in the repo: not in a page, a doc, a commit message or a committed scratch file.
  `IMAGE_ENC_KEY` lives in the environment and `.env.local`, never in git.
- ⛔ Never print an environment or a key: names only (`printenv NAME` only for a non-secret).
- ⛔ Never skip or switch off the pre-commit hook: no `--no-verify`, no `-n`, no unsetting
  `core.hooksPath`. A false positive gets an `[[allowlists]]` entry with a `description` in
  `.gitleaks.toml`, approved by the owner. The hook and `.gitleaks.toml` are copies of
  network-config's masters: change the master first.

## Rule files

Claude Code loads these when you touch a matching file. If your tool doesn't, read the file before
you start.

| When you… | Read |
| --- | --- |
| author or work a plan, read or edit the queue, file, rule, archive or work a ticket (`docs/proposals/`, `docs/plans/`, `docs/bugs/`, `docs/tech-debt/`), edit `docs/tracker.json`, or see a `CW-<n>` id | [.claude/rules/planning.md](.claude/rules/planning.md) |
| run a tracker verb: "queue up", `plan check`, `plan approve`, `decision add`, `rule` and `list`, `ticket id next`, `new`, `plan`, `rule`, `archive`, `migrate`, `outcome` and `record`, `tracker tag add`, `generate` and `check`, `queue check`, `ready`, `hold`, `lift`, `report` and `sync-tags`, `index check`, `generate` and `convert`, `delegate-phase`, `phase check` and `phase merged`, the provider verbs | [.claude/rules/tracker-verbs.md](.claude/rules/tracker-verbs.md) |
