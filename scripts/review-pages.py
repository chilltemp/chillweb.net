#!/usr/bin/env python3
"""Show edits to the site's pages as a highlighted, rendered page the owner can approve.

    python3 -I scripts/review-pages.py [--base HEAD] [--note homepage/common="Why it changed"]

Builds the working tree's pages and the base's in one scratch copy of the site, compares the rendered
text, and writes .tmp/review/page.html: one question per changed page (Approve / Change it / Undo),
for `atrium html publish`. Nothing in the checkout changes. How it's used: .claude/rules/writing.md.
Python's standard library only. Needs `npm install` to have run.
"""
import argparse, difflib, html, pathlib, re, shutil, subprocess, sys
from html.parser import HTMLParser

DOCS = 'src/content/docs'
MAX_QUESTIONS = 5  # atrium's guidance per page; past it, the smallest edits share one question
SAME = 0.6         # below this, show the whole old block then the whole new one
VOID = {'img', 'br', 'hr', 'link', 'input', 'meta', 'source', 'path', 'wbr'}
GROUPS = ('ul', 'ol', 'aside', 'div', 'section', 'table', 'tbody', 'thead', 'tr')


def git(*args, cwd=None):
    return subprocess.run(['git', *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


# --- the scratch build ---------------------------------------------------------------------------

def slug_of(path):
    s = re.sub(r'\.mdx?$', '', path[len(DOCS) + 1:])
    return '' if s == 'index' else re.sub(r'/index$', '', s)


def build(root, out, base):
    """Build the working tree, with the base's pages beside it under /rev-base/."""
    site = out / 'site'
    shutil.rmtree(site, ignore_errors=True)
    site.mkdir(parents=True)
    skip = ['/.git', '/.tmp', '/dist', '/node_modules', '/presentations', '/docs', '.env*']
    subprocess.run(['rsync', '-a', *[f'--exclude={s}' for s in skip], f'{root}/', f'{site}/'], check=True)
    # An APFS clone is instant and takes no space; elsewhere, a plain copy.
    if subprocess.run(['cp', '-cR', root / 'node_modules', site / 'node_modules'], capture_output=True).returncode:
        shutil.rmtree(site / 'node_modules', ignore_errors=True)
        shutil.copytree(root / 'node_modules', site / 'node_modules', symlinks=True)
    old = out / 'base'
    shutil.rmtree(old, ignore_errors=True)
    old.mkdir()
    tar = subprocess.run(['git', 'archive', base, DOCS], cwd=root, check=True, capture_output=True).stdout
    subprocess.run(['tar', '-x', '-C', old], input=tar, check=True)
    shutil.move(old / DOCS, site / DOCS / 'rev-base')
    shutil.rmtree(old)
    r = subprocess.run(['npx', 'astro', 'build'], cwd=site, capture_output=True, text=True)
    if r.returncode:
        sys.exit('The scratch build failed:\n' + (r.stdout + r.stderr)[-3000:])
    return site / 'dist'


# --- a small HTML tree ---------------------------------------------------------------------------

class Node:
    def __init__(self, tag, attrs=()):
        self.tag, self.attrs, self.kids = tag, dict(attrs), []

    @property
    def classes(self):
        return (self.attrs.get('class') or '').split()

    @property
    def elements(self):
        return [k for k in self.kids if isinstance(k, Node)]


class Tree(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = Node('root')
        self.stack = [self.root]
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs)
        self.stack[-1].kids.append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].kids.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        if tag in VOID or all(n.tag != tag for n in self.stack):
            return
        while self.stack.pop().tag != tag:
            pass

    def handle_data(self, data):
        self.stack[-1].kids.append(data)


def esc(s):
    return html.escape(s, quote=False)


def open_tag(n, extra=''):
    a = {k: v for k, v in n.attrs.items() if k != 'id'}
    if extra:
        a['class'] = f"{a.get('class') or ''} {extra}".strip()
    return '<' + n.tag + ''.join(f' {k}' if v is None else f' {k}="{html.escape(v)}"' for k, v in a.items()) + '>'


def render(n, extra=''):
    if isinstance(n, str):
        return esc(n)
    if n.tag in VOID:
        return open_tag(n, extra)
    return open_tag(n, extra) + ''.join(map(render, n.kids)) + f'</{n.tag}>'


def text(n):
    return n if isinstance(n, str) else ''.join(map(text, n.kids))


def find(n, test):
    if isinstance(n, str):
        return None
    return n if test(n) else next((r for k in n.kids if (r := find(k, test))), None)


def find_all(n, test):
    return [n] if test(n) else [r for k in n.elements for r in find_all(k, test)]


def prune(n, test):
    n.kids = [k for k in n.kids if isinstance(k, str) or not test(k)]
    for k in n.elements:
        prune(k, test)


class Page:
    """A built page: its title, its shown date and the blocks of its content."""

    def __init__(self, dist, slug):
        root = Tree((dist / slug / 'index.html').read_text()).root
        body = find(root, lambda n: 'sl-markdown-content' in n.classes)
        prune(body, lambda n: n.tag in ('script', 'link', 'button') or {'sl-anchor-link', 'copy'} & set(n.classes))
        for a in find_all(body, lambda n: n.tag == 'a'):
            if (a.attrs.get('href') or '').startswith('/'):
                a.attrs['href'] = 'https://www.chillweb.net' + re.sub(r'^/rev-base', '', a.attrs['href'])
        for img in find_all(body, lambda n: n.tag == 'img'):
            if (img.attrs.get('src') or '').startswith('/'):
                img.attrs['src'] = str(dist) + img.attrs['src']  # `atrium html publish` inlines it
            for k in ('srcset', 'loading', 'decoding', 'fetchpriority'):
                img.attrs.pop(k, None)
        for n in find_all(body, lambda n: n.tag in ('del', 'ins')):
            n.tag = 's' if n.tag == 'del' else 'u'  # the page's own ~~strikethrough~~ isn't an edit
        self.title = text(find(root, lambda n: n.tag == 'h1'))
        date = find(root, lambda n: n.tag == 'time')
        self.date = text(date) if date else ''
        self.blocks = [k for k in body.kids if isinstance(k, Node) or k.strip()]


# --- comparing -----------------------------------------------------------------------------------

def kind(n):
    if isinstance(n, str):
        return 'text'
    return 'code' if 'expressive-code' in n.classes else 'list' if n.tag in ('ul', 'ol') else n.tag


def tokens(n, stack=()):
    """The words of a block, each with the inline tags it sits in."""
    out = []
    for k in [n] if isinstance(n, str) else n.kids:
        if isinstance(k, str):
            out += [(w, stack) for w in re.findall(r'\s+|\S+', k)]
        elif k.tag in VOID:
            out.append((render(k), stack + ('RAW',)))
        else:
            out += tokens(k, stack + (open_tag(k),))
    return out


def join(words):
    out, cur = '', ()
    for w, stack in [*words, ('', ())]:
        raw = bool(stack) and stack[-1] == 'RAW'
        stack = stack[:-1] if raw else stack
        n = 0
        while n < min(len(cur), len(stack)) and cur[n] == stack[n]:
            n += 1
        out += ''.join('</' + re.match(r'<(\w+)', t)[1] + '>' for t in reversed(cur[n:])) + ''.join(stack[n:])
        out, cur = out + (w if raw else esc(w)), stack
    return out


def mark_words(a, b):
    runs, ops = [], difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    for i, (op, a1, a2, b1, b2) in enumerate(ops):
        # A single kept word between two changes reads as noise: make it part of the change.
        lone = 0 < i < len(ops) - 1 and sum(1 for w, _ in a[a1:a2] if w.strip()) < 2
        same = op == 'equal' and not lone
        if not same and runs and not runs[-1][0]:
            runs[-1][2], runs[-1][4] = a2, b2
        else:
            runs.append([same, a1, a2, b1, b2])
    out = ''
    for same, a1, a2, b1, b2 in runs:
        if same:
            out += join(b[b1:b2])
            continue
        if any(w.strip() for w, _ in a[a1:a2]):
            out += f'<del>{join(a[a1:a2])}</del>'
        if b2 > b1:
            out += f'<ins>{join(b[b1:b2])}</ins>'
    return out


def mark_code(a, b, extra='', fold='unchanged'):
    """A code block, with changed lines marked and long unchanged stretches folded (fold=None: never)."""
    def lines(n):
        return find_all(n, lambda x: 'ec-line' in x.classes)

    def title(n):
        t = find(n, lambda x: 'title' in x.classes)
        return text(t) if t else ''

    la, lb = lines(a), lines(b)
    match = difflib.SequenceMatcher(None, [text(x).strip('\n') for x in la], [text(x).strip('\n') for x in lb], autojunk=False)
    rows = []
    for op, a1, a2, b1, b2 in match.get_opcodes():
        if op == 'equal':
            rows += [('', x) for x in lb[b1:b2]]
        else:
            rows += [('rv-del', x) for x in la[a1:a2]] + [('rv-ins', x) for x in lb[b1:b2]]
    changed = [i for i, (k, _) in enumerate(rows) if k]
    out, folded = '', 0
    for i, (k, x) in enumerate([*rows, (None, None)]):
        show = k is None or not fold or len(rows) <= 8 or any(abs(i - j) <= 1 for j in changed) or (not changed and i < 3)
        if not show:
            folded += 1
            continue
        if folded:
            out += f'<div class="rv-fold">{folded} {fold} line{"s" * (folded > 1)}</div>'
            folded = 0
        if x:
            out += render(x, k)
    ta, tb = title(a), title(b)
    name = esc(tb) if ta == tb else ' '.join(f'<{t}>{esc(v)}</{t}>' for t, v in (('del', ta), ('ins', tb)) if v)
    head = f'<figcaption class="header"><span class="title">{name}</span></figcaption>' if ta or tb else ''
    return f'<div class="expressive-code {extra}"><figure class="frame has-title not-content">{head}<pre><code>{out}</code></pre></figure></div>'


def alike(a, b):
    if kind(a) != kind(b):
        return 0
    ta, tb = text(a), text(b)
    if ta == tb:
        return 1
    ratio = difflib.SequenceMatcher(None, ta.split(), tb.split(), autojunk=False).ratio()
    return ratio if ratio >= (0.3 if kind(b) in ('code', 'list', 'aside', 'table') else SAME) else 0


def align(a, b):
    score = [[alike(x, y) for y in b] for x in a]
    best = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in reversed(range(len(a))):
        for j in reversed(range(len(b))):
            pair = best[i + 1][j + 1] + score[i][j] if score[i][j] else 0
            best[i][j] = max(best[i + 1][j], best[i][j + 1], pair)
    i = j = 0
    while i < len(a) or j < len(b):
        if i < len(a) and j < len(b) and score[i][j] and best[i][j] == best[i + 1][j + 1] + score[i][j]:
            yield a[i], b[j]
            i, j = i + 1, j + 1
        elif i < len(a) and best[i][j] == best[i + 1][j]:
            yield a[i], None
            i += 1
        else:
            yield None, b[j]
            j += 1


def plain(n, fold='more'):
    return mark_code(n, n, fold=fold) if kind(n) == 'code' else render(n)


def mark(a, b):
    """(changed, html) for one pair of blocks; either may be None."""
    if a is None or b is None:
        n, cls = (b, 'rv-ins') if a is None else (a, 'rv-del')
        if isinstance(n, str):
            return True, f'<span class="{cls}">{esc(n)}</span>'
        return True, mark_code(n, n, cls, 'more') if kind(n) == 'code' else render(n, cls)
    if kind(b) == 'code':
        out = mark_code(a, b)
        return any(m in out for m in ('rv-ins', 'rv-del', '<ins>', '<del>')), out
    if render(a) == render(b):
        return False, render(b)
    if isinstance(b, Node) and b.tag in GROUPS:
        parts = [mark(x, y) for x, y in align(a.elements, b.elements)]
        if any(c for c, _ in parts):
            return True, open_tag(b) + ''.join(h for _, h in parts) + f'</{b.tag}>'
    words = mark_words(tokens(a), tokens(b))
    changed = '<ins>' in words or '<del>' in words
    return changed, words if isinstance(b, str) else f'{open_tag(b)}{words}</{b.tag}>'


# --- the review page -----------------------------------------------------------------------------

STYLE = '''
html,body{background:transparent!important;margin:0}
body{color:var(--text);font:var(--text-size)/1.5 var(--font-sans);min-height:0}
.rv-q{margin:0 0 44px}
.rv-q>h2{font:600 1.25em/1.3 var(--font-sans);color:var(--text);margin:0 0 4px}
.rv-q>h3{font:600 1em/1.3 var(--font-sans);color:var(--text);margin:18px 0 6px}
.rv-note{color:var(--text-muted);margin:0 0 12px}
.rv-q>input{position:absolute;opacity:0;pointer-events:none}
.rv-tabs{display:flex;gap:4px;margin:0 0 8px}
.rv-tabs label{flex:1;min-height:44px;display:grid;place-items:center;border-radius:var(--radius-sm);background:var(--tile);color:var(--text-muted);cursor:pointer;font-size:.92em}
.rv-pane{display:none}
.rv-t0:checked~.rv-p0,.rv-t1:checked~.rv-p1,.rv-t2:checked~.rv-p2{display:block}
.rv-t0:checked~.rv-tabs .rv-l0,.rv-t1:checked~.rv-tabs .rv-l1,.rv-t2:checked~.rv-tabs .rv-l2{background:var(--accent-fill);color:var(--accent-foreground)}
.rv-q>input:focus-visible~.rv-tabs{outline:2px solid var(--accent);outline-offset:2px;border-radius:var(--radius-sm)}
.rv-sheet{background:#111;color:#e4e7ec;border-radius:var(--radius);padding:16px;overflow-wrap:anywhere;font-family:var(--sl-font,system-ui,sans-serif)}
.rv-sheet main{padding:0}
.rv-sheet h1{font-size:1.7em;line-height:1.2;margin:0 0 16px;font-weight:600}
.rv-sheet .sl-markdown-content{font-size:16px;line-height:1.7}
.rv-sheet img{max-width:100%;height:auto}
.rv-sheet pre{overflow-x:auto}
.rv-sheet figure{margin:0}
.rv-sheet .ec-line .code{white-space:pre-wrap!important;padding-inline:12px}
.rv-date,.rv-in{color:#8b949e;font-size:.85em}
.rv-date{margin:16px 0 0}
.rv-in{margin:22px 0 8px!important}
.rv-in:first-child{margin-top:0!important}
.rv-fold{color:#8b949e;font-size:.85em;padding:4px 12px;background:#1b1b1b}
ins{background:#14532d;color:#dcfce7;text-decoration:none;border-radius:3px;padding:1px 2px}
del{background:#5f1d1d;color:#fecaca;text-decoration:line-through;border-radius:3px;padding:1px 2px;margin-right:2px}
ins code,del code,.rv-ins code,.rv-del code{background:transparent!important;color:inherit}
ins a,del a{color:inherit!important}
.rv-sheet .sl-markdown-content .rv-ins{background:#14532d99!important;border-radius:4px;box-shadow:0 0 0 4px #14532d99}
.rv-sheet .sl-markdown-content .rv-del{background:#5f1d1d99!important;border-radius:4px;box-shadow:0 0 0 4px #5f1d1d99;text-decoration:line-through;color:#fecaca}
.rv-sheet .ec-line.rv-ins,.rv-sheet .ec-line.rv-del{box-shadow:none!important;border-radius:0!important}
.rv-choices{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin-top:12px}
.rv-choice{background:var(--tile);border:1px solid var(--border);border-radius:var(--radius);padding:10px 12px;min-height:44px;cursor:pointer}
.rv-choice span{display:block;color:var(--text-muted);font-size:.9em}
'''


def swap(a, b):
    return esc(b) if a == b else ' '.join(f'<{t}>{esc(v)}</{t}>' for t, v in (('del', a), ('ins', b)) if v)


def sheet(title, body, date=''):
    h1 = f'<h1 id="_top">{title}</h1>' if title else ''
    foot = f'<p class="rv-date">Last updated: {date}</p>' if date else ''
    return f'<div class="rv-sheet"><main>{h1}<div class="sl-markdown-content">{body}</div>{foot}</main></div>'


class Edit:
    """One changed page."""

    def __init__(self, dist, slug, status, note):
        self.slug, self.status, self.note = slug, status, note
        self.new = Page(dist, slug) if status != 'D' else None
        self.old = Page(dist, f'rev-base/{slug}'.rstrip('/')) if status != 'A' else None
        self.name = (self.new or self.old).title
        self.pairs = []
        if self.old and self.new:
            self.pairs = [(b, *mark(a, b)) for a, b in align(self.old.blocks, self.new.blocks)]
        marks = find_all(Tree(''.join(h for _, _, h in self.pairs)).root,
                         lambda n: n.tag in ('ins', 'del') or {'rv-ins', 'rv-del'} & set(n.classes))
        self.size = sum(len(text(n).split()) for n in marks)

    def whole(self, page, fold='more'):
        return sheet(esc(page.title), ''.join(plain(b, fold) for b in page.blocks), esc(page.date))

    def marked(self):
        return sheet(swap(self.old.title, self.new.title), ''.join(h for _, _, h in self.pairs), swap(self.old.date, self.new.date))

    def excerpt(self):
        """Only the changed blocks, each under the heading it belongs to."""
        out, head = '', ''
        for b, changed, h in self.pairs:
            if isinstance(b, Node) and 'sl-heading-wrapper' in b.classes:
                head = text(b)
            if changed:
                out += (f'<p class="rv-in">in {esc(head)}</p>' if head else '') + h
                head = ''
        title = swap(self.old.title, self.new.title) if self.old.title != self.new.title else ''
        return sheet(title, out, swap(self.old.date, self.new.date) if self.old.date != self.new.date else '')


def choices(*options):
    return '<div class="rv-choices">' + ''.join(
        f'<div class="rv-choice" data-choice="{v}" data-choice-label="{l}"><b>{l}</b><span>{d}</span></div>'
        for v, l, d in options) + '</div>'


def question(qid, tab, ask, note, body, picks):
    note = f'<p class="rv-note">{esc(note)}</p>' if note else ''
    return f'<section class="rv-q" data-ask="{qid}" data-ask-title="{html.escape(tab)}"><h2>{esc(ask)}</h2>{note}{body}{picks}</section>'


def own_question(e):
    qid = re.sub(r'[^A-Za-z0-9_-]', '-', e.slug or 'home')[:64]
    change = ('change', 'Change it', 'Say what in “Your words”')
    tab = ' '.join(e.name.split()[:3])
    if e.status == 'A':
        return question(qid, tab, f'Publish the new page “{e.name}”?', e.note, e.whole(e.new, fold=None), choices(('approve', 'Approve', 'Add the page'), change, ('undo', 'Don’t add it', 'Delete the draft')))
    if e.status == 'D':
        return question(qid, tab, f'Delete the page “{e.name}”?', e.note, e.whole(e.old), choices(('approve', 'Approve', 'Delete it'), ('undo', 'Keep the page', 'Put it back')))
    views = [('Changes', e.marked()), ('Result', e.whole(e.new)), ('Before', e.whole(e.old))]
    body = ''.join(f'<input type="radio" name="t-{qid}" id="{qid}-{i}" class="rv-t{i}"{" checked" if not i else ""}>' for i in range(3))
    body += '<div class="rv-tabs">' + ''.join(f'<label for="{qid}-{i}" class="rv-l{i}">{n}</label>' for i, (n, _) in enumerate(views)) + '</div>'
    body += ''.join(f'<div class="rv-pane rv-p{i}">{h}</div>' for i, (_, h) in enumerate(views))
    return question(qid, tab, f'Approve the edits to “{e.name}”?', e.note, body, choices(('approve', 'Approve', 'Use the new version'), change, ('undo', 'Undo it', 'Keep the page as it was')))


def shared_question(edits):
    body = ''.join(f'<h3>{esc(e.name)}</h3>' + (f'<p class="rv-note">{esc(e.note)}</p>' if e.note else '') + e.excerpt() for e in edits)
    return question('small-edits', 'Small edits', f'Approve the small edits on {len(edits)} other pages?', 'Only the changed parts are shown.', body, choices(
        ('approve', 'Approve all', 'Every edit above'), ('change', 'All but some', 'Say which in “Your words”'), ('undo', 'Undo them', 'Keep these pages as they were')))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--base', default='HEAD', help='the git ref to compare the working tree with (default HEAD)')
    ap.add_argument('--note', action='append', default=[], metavar='PAGE=TEXT', help='a line under that page\'s question, e.g. homepage/common="Why"; the home page is index')
    args = ap.parse_args()
    root = pathlib.Path(git('rev-parse', '--show-toplevel').strip())
    out = root / '.tmp/review'
    out.mkdir(parents=True, exist_ok=True)

    status = {}
    for line in git('diff', '--name-status', '--no-renames', args.base, '--', DOCS, cwd=root).splitlines():
        s, path = line.split('\t')
        status[path] = s
    for path in git('ls-files', '--others', '--exclude-standard', '--', DOCS, cwd=root).splitlines():
        status[path] = 'A'
    other = [p for p in status if not re.search(r'\.mdx?$', p)]
    pages = {slug_of(p): s for p, s in status.items() if p not in other}
    if not pages:
        sys.exit(f'No page under {DOCS} differs from {args.base}.')
    notes = dict(n.split('=', 1) for n in args.note)
    notes = {'' if k == 'index' else re.sub(r'/index$', '', k): v for k, v in notes.items()}
    if unknown := set(notes) - set(pages):
        sys.exit(f'--note names a page with no edits: {", ".join(sorted(unknown))}. Edited: {", ".join(p or "index" for p in sorted(pages))}')

    dist = build(root, out, args.base)
    edits = [Edit(dist, slug, s, notes.get(slug, '')) for slug, s in sorted(pages.items())]
    own, small = edits, []
    if len(edits) > MAX_QUESTIONS:
        # A new or deleted page always gets its own question.
        small = sorted((e for e in edits if e.status == 'M'), key=lambda e: e.size)[:len(edits) - MAX_QUESTIONS + 1]
        own = [e for e in edits if e not in small]
    body = ''.join(map(own_question, own)) + (shared_question(sorted(small, key=lambda e: e.slug)) if small else '')

    css = ''.join(p.read_text() for p in sorted((dist / '_astro').glob('*.css')) if 'print' not in p.name)
    css = re.sub(r'@font-face\{[^}]*\}', '', css)
    key = '<p class="rv-note"><ins>Green</ins> is added, <del>red</del> is removed. Long code is folded.</p>'
    (out / 'page.html').write_text(
        '<!doctype html><html lang="en" data-theme="dark" data-asks-id="page-review"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width">'
        f'<style>{css}</style><style>{STYLE}</style></head><body>{key}{body}</body></html>')

    for e in edits:
        print(f'{e.status}  {e.slug or "index"}' + ('  (shared question)' if e in small else ''))
    if other:
        print('Not shown, changed beside the pages: ' + ', '.join(sorted(other)))
    print(f'\nWrote {(out / "page.html").relative_to(root)}. Next:\n'
          '  atrium html preview .tmp/review/page.html --width 390\n'
          '  atrium html publish .tmp/review/page.html --title "Review page edits"')


if __name__ == '__main__':
    main()
