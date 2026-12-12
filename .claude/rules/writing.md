---
description: "Use when writing or editing a site page (src/content/docs/), or drafting any other text published under the owner's name: the owner's voice, page shape and formatting."
paths:
  - 'src/content/docs/**'
---

# Writing in the owner's style

- Start with the project-wide rules in [AGENTS.md](../../AGENTS.md). Frontmatter rules are there.
- This covers text published as the owner's: the site's pages. Plans, rules, tickets and the README
  keep their own plainer style.
- **The evidence is small:** about 800 words of prose on the pages as they stood at commit `6f6e19f`
  (December 2025), all short how-to notes. Where this guide is silent, ask instead of guessing.

## Samples

Read one or two before drafting:

- [scanner/index.mdx](../../src/content/docs/scanner/index.mdx): a long build log. Best for voice.
  Skip the `fstab` part marked "from Google".
- [homepage/sanitize_button.mdx](../../src/content/docs/homepage/sanitize_button.mdx): the standard
  snippet page.
- [uptime_kuma/iframe_support.mdx](../../src/content/docs/uptime_kuma/iframe_support.mdx): problem,
  then workaround. The `:::danger` text is quoted from the Uptime Kuma wiki.
- [site/encrypted_git_files.mdx](../../src/content/docs/site/encrypted_git_files.mdx): only the
  opening, above "Usage". Best example of explaining why.

**Approved, but not the owner's own writing:** `site/index.mdx`, `site/favicon.mdx` after its first
line, and "Usage" in `site/encrypted_git_files.mdx`. Agents wrote them and the owner approved them on
2026-12-12. Use them to see what passes, and the samples above to learn the voice. The owner's 2025
versions are in git: `git show 6f6e19f:src/content/nextjs/<page>.mdx`.

## Voice

- **Notes to self that others may read.** The home page says it: "Some pages are written like a
  tutorial, while others are just commands I don't want to forget."
- **Open with what it does, or the problem.** No introduction. "Replaces `{MY_IP}` in a Greeting
  Widget with your public IP address." / "Uptime Kuma doesn't want to run in an iFrame."
- **Short sentences.** Nine words is typical, about 20 the longest. One idea each.
- **"I" for what the owner did, has or decided; "you" or a bare command for the reader.** "So I ended
  up using a bluetooth keyboard." / "Add this environment variable". Rarely "we".
- **Contractions and everyday words:** don't, can't, I'm, stuff, etc.
- **Starting with So, But or Since is fine,** and so is a fragment, or a missing "I":
  "Strange?  Yeah..." / "Used https://realfavicongenerator.net/ to generate all the appropriate files."
- **Reasons are practical and one sentence long.** "I purchased licenses to use these files on the
  web, but not distribute them.  So I can't include them in a public git repo."
- **Say what didn't work.** "I could never get the on-screen keyboard to work in kiosk mode." Limits
  and dead ends stay on the page; an outdated step gets struck through with a `FIXED:` note.
- **Hedge only where it's true:** "may not work consistently", "It's best to avoid", "I recommend".
- **Dry humour, rarely.** One or two asides or emoji on a page at most, next to something real: "(Yes, I
  could have cropped the photo, but... cat tax 😺)". Most pages have none.
- **Credit people and sources.** "Thanks to" with a link, "Many thanks to:" with a list, `Source:`
  with a URL. Text taken from elsewhere is labelled: "below is from Google, and edited".

## Page shape

- **Snippet page:** one or two sentences on what it does, `## Sample` (a screenshot, then the config
  that made it), `## The Code`, then options and cautions. A dependency goes in a `:::note` right
  under "The Code": "Needs `replaceAllText()` from [common code](./common)".
- **Build log:** photo, parts list, thanks, then one `##` per stage in the order it was done.
- **Command note:** headings and code blocks, with the explanation as a comment in the code. Prose is
  optional: [mac/dvd.mdx](../../src/content/docs/mac/dvd.mdx) has none.
- **Section index:** the project's URL on its own line. That can be the whole page, or add a short
  paragraph on how the owner uses it and a screenshot
  ([homepage/index.mdx](../../src/content/docs/homepage/index.mdx)).
- **Stop when the content stops.** No summary, conclusion, "next steps" or sign-off.
- Let code and screenshots carry the page. Text says what they can't: why, where it goes, what breaks.

## Formatting

- Code blocks name the file in `title="…"`, or the screen the code is pasted into. Shell commands have
  no title.
- Numbered lists for clicks and steps in order, `*` bullets for everything else. Items are fragments.
- A table only for options (`label`, `className`) or before/after pictures.
- Headings are short and plain: "Upload to SMB share", "Kiosk mode", "The Code".
- Asides: `:::note` for a dependency, `:::caution` for something that doesn't work, `:::danger` for a
  security risk. One or two on a page. Inline, `WARNING:` or `Note:` also works.
- A bare URL is fine for a project's home page or a source. Otherwise link the name of the thing.
- Example values are the reserved ones: `example.com`, `192.0.2.0`. ⛔ Never a real domain, address or
  key from the owner's network, in text or in a screenshot.
- The owner types two spaces after a full stop. It renders the same: don't "fix" it.

## Not the owner's style

The sample pages don't do these:

- Em dashes and semicolons. Use a full stop, or brackets.
- Bold lead-ins on bullets, or bold for emphasis. (The one bold line labels the Google text.)
- "In this guide we'll…", "Let's dive in", "simply", "powerful", "seamless", "robust".
- Rhetoric: "it's not X, it's Y", or a punchy closing line.
- Explaining basics the reader can look up (what Docker or nginx is). Link it.

**Spelling mistakes aren't style.** Write new text clean. Keep the loose grammar; fix only what would
make a reader stop.

## Example

An agent's first version:

> To add a file, put it in `public/enc/` and run `npm run encrypt`. It re-encrypts every decrypted
> file there (each with a new salt), so commit only the new `.enc` and `git restore` the others.

The rewrite the owner approved:

> To add a file:
> 1. Put it in `public/enc/`
> 2. `npm run encrypt`
> 3. Commit the new `.enc` file
>
> WARNING: This re-encrypts everything in the folder, not just the new file!  Use `git restore` on the
> others.

## Working on a draft

- ⛔ **Never invent the owner's experience.** Every "I tried", "I use", opinion, reason or joke comes
  from the owner, a page or git. If a draft needs one, ask, or leave `[owner: why this one?]` in it
  and list the gaps when you hand it over. No gap marker is ever committed.
- **Editing an existing page:** keep the owner's sentences. Change what the task needs, fix clear
  typos, and say which. Don't smooth the rest.
- **Longer pieces** (the CW-2 talk write-up): there's no sample of one. Keep the voice above, use
  more headings, and get the owner's OK on the opening section before drafting the rest.
- **When the owner rewrites a draft,** compare the two. A change they'd make again becomes a line here,
  with their wording as the example.

## Getting the owner's approval

The owner reviews page edits in a highlighted view of the rendered pages, often on a phone, and
approves each page there (their choice, 2026-12-12).

1. Edit the pages in the working tree. Don't commit. (A Director's worker commits on its own branch,
   and reviews with `--base dev`.)
2. `python3 -I scripts/review-pages.py` builds both versions in `.tmp/review/` and writes `page.html`.
   `--base <ref>` compares with something other than `HEAD`. `--note <page>="…"` puts a line under that
   page's question: what changed and why, and any line you want checked.
3. Look at it: `atrium html preview .tmp/review/page.html --width 390`. If a hook stops you reading its
   PNGs, `atrium html open` the page and `atrium browser screenshot <pane> --path .tmp/<name>.png`.
4. `atrium html publish .tmp/review/page.html --title "Review page edits"`, and paste the fence it
   prints into your reply.
5. Undo what the owner rejects, change what they ask for, and review again if the words changed. Commit
   only what they approved.
