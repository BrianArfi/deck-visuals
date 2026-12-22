# python-ok: public skill, runs on strangers' machines with no build step; plugin directories reject binaries
"""png, pdf and notes of a built deck. deck.py loads this file only for the export commands."""
import json
import os
import re
import tempfile
from pathlib import Path

PX_W, PX_H = 1280, 720


class Deck:
    """The built HTML of the file the person named, and what is inside it."""

    def __init__(self, deck, name):
        self.cli = deck
        path = Path(name)
        if path.suffix.lower() in ('.html', '.htm'):
            self.html = path
            page = deck.read(path)
        else:
            text = deck.read(path)
            page, _ = deck.render(text, path.resolve().parent)
            self.html = path.with_suffix('.html')
            if self.html.exists() and 'id="deck-source"' not in deck.read(self.html):
                raise deck.Problem('%s exists and was not built by deck.py. Build with: deck.py build %s -o other.html'
                                   % (self.html, path))
            save(deck, self.html, page.encode('utf-8'))
        found = re.search(r'<script type="application/json" id="deck-data">(.*?)</script>', page, re.S)
        if not found:
            raise deck.Problem('%s was not built by deck.py. Name the deck.md, or a deck built from it.' % self.html)
        self.data = json.loads(found.group(1))
        self.slides = self.data['slides']

    def out(self, given, ending):
        out = Path(given) if given else self.html.with_name(self.html.stem + ending)
        if out.resolve() == self.html.resolve():
            raise self.cli.Problem('the output would overwrite the deck. Name another file with -o.')
        return out


def save(deck, path, data):
    """Write the whole file or nothing."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, tmp = tempfile.mkstemp(dir=str(path.parent), suffix='.part')
    try:
        with os.fdopen(handle, 'wb') as f:
            f.write(data)
        os.replace(tmp, path)
    except PermissionError:
        raise deck.Problem('%s cannot be written. It is probably open in another program: close it there and '
                           'run again, or name another file with -o.' % path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def size_of(n):
    return '%.1f MB' % (n / 1048576) if n >= 1048576 else '%d KB' % max(1, round(n / 1024))


def open_tab(br, d, query, w=PX_W, h=PX_H, scale=1):
    tab = br.tab(w, h, scale)
    tab.media('light', reduced=True)
    tab.goto(d.html.resolve().as_uri() + query)
    tab.eval('DECK.ready')
    return tab


SHOW = ('new Promise(done => { DECK.go(%d); '
        'requestAnimationFrame(() => requestAnimationFrame(() => done(true))); })')


def pictures(d, numbers, width, height):
    """One PNG per slide number (from 1): one browser, one page load."""
    import chrome
    scale = min(width / PX_W, height / PX_H)
    with chrome.Browser(timeout=60) as br:
        tab = open_tab(br, d, '?still', round(width / scale), round(height / scale), scale)
        for n in numbers:
            tab.eval(SHOW % (n - 1))
            yield n, tab.shot()


def pick(deck, text, count):
    """'2,5-7' -> [2, 5, 6, 7]"""
    if not text:
        return list(range(1, count + 1))
    out = []
    for part in text.split(','):
        m = re.fullmatch(r'\s*(\d+)(?:\s*-\s*(\d+))?\s*', part)
        a, b = (int(m.group(1)), int(m.group(2) or m.group(1))) if m else (0, 0)
        if not 1 <= a <= b <= count:
            raise deck.Problem('--slides "%s": use numbers from 1 to %d, like 2,5-7' % (text, count))
        out += [n for n in range(a, b + 1) if n not in out]
    return out


def png(a, deck):
    d = Deck(deck, a.file)
    m = re.fullmatch(r'(\d{2,5})x(\d{2,5})', a.size.lower())
    if not m:
        raise deck.Problem('--size wants width x height, like 1920x1080')
    width, height = int(m.group(1)), int(m.group(2))
    numbers = pick(deck, a.slides, len(d.slides))
    if a.sheet:
        if a.slides:
            raise deck.Problem('--sheet shows every slide. Use --sheet or --slides, not both.')
        import chrome
        out = d.out(a.out, '-sheet.png')
        with chrome.Browser(timeout=60) as br:
            tab = open_tab(br, d, '?still')
            tab.size(1368, 720)
            tab.eval('DECK.mode("grid")')
            data = tab.shot(full=True)
        save(deck, out, data)
        print('%s  %s, %d slides on one picture' % (out, size_of(len(data)), len(numbers)))
        return 0
    folder, total = d.out(a.out, '-png'), 0
    if folder.is_file():
        raise deck.Problem('%s is a file. -o names the folder for the pictures.' % folder)
    for n, data in pictures(d, numbers, width, height):
        save(deck, folder / ('slide-%02d.png' % n), data)
        total += len(data)
    print('%s  %d file%s, %s' % (folder, len(numbers), '' if len(numbers) == 1 else 's', size_of(total)))
    return 0


# Notes pages: the slide smaller at the top, the notes under it, one page per slide.
HANDOUT = r'''(notes => {
const css = document.createElement('style');
css.textContent = `body.handout .cell{width:1280px!important;height:720px!important;background:#fff;color:#111}
body.handout .frame{position:absolute!important;left:200px;top:24px;width:880px!important;height:495px!important;overflow:hidden;box-shadow:0 0 0 1px #bbb!important}
body.handout .slide{position:absolute!important;left:0;top:0;transform:scale(.6875)!important}
.handnote{position:absolute;left:100px;top:540px;width:1080px;height:156px;overflow:hidden;font:18px/1.45 system-ui,sans-serif;white-space:pre-wrap;color:#111}`;
document.head.append(css);
document.body.classList.add('handout');
const cut = [];
DECK.cells.forEach((cell, i) => {
  const box = document.createElement('div');
  box.className = 'handnote'; box.dir = 'auto'; box.textContent = notes[i] || '';
  cell.append(box);
  let size = 18;
  while (box.scrollHeight > box.clientHeight + 1 && size > 9) box.style.fontSize = (size -= .5) + 'px';
  if (box.scrollHeight > box.clientHeight + 1) cut.push(i + 1);
});
return cut;
})'''


def pdf(a, deck):
    import chrome
    d = Deck(deck, a.file)
    out = d.out(a.out, '-notes.pdf' if a.notes else '.pdf')
    with tempfile.TemporaryDirectory() as tmp, chrome.Browser(timeout=60) as br:
        tab = open_tab(br, d, '?print&still')
        tab.eval('(() => { const s = document.createElement("style"); s.textContent = '
                 '"@media print{.cell:last-child{break-after:auto!important}}"; document.head.append(s); })()')
        cut = tab.eval(HANDOUT, [s['notes'] for s in d.slides]) if a.notes else []
        made = Path(tmp) / 'deck.pdf'
        tab.pdf(made, width_in=13.333, height_in=7.5)
        data = made.read_bytes()
    save(deck, out, data)
    print('%s  %s, %d pages%s%s' % (out, size_of(len(data)), len(d.slides), ' with notes' if a.notes else '',
                                    '. Notes too long on slide %s: the end is cut'
                                    % ', '.join(map(str, cut[:12])) if cut else ''))
    return 0


def plain(text):
    return re.sub(r'\*\*|[*`]', '', text or '')


def seconds_of(slide):
    try:
        return max(0.0, float(slide['opts'].get('time') or 0))
    except ValueError:
        return 0.0


def clock(seconds):
    return '%d:%02d' % divmod(int(round(seconds)), 60)


def script(data):
    """The speaker script as markdown."""
    slides, meta = data['slides'], data['meta']
    total = sum(map(seconds_of, slides))
    if total:
        missing = sum(1 for s in slides if not seconds_of(s))
        when = clock(total) + (' (%d slide%s without time:)' % (missing, '' if missing == 1 else 's') if missing else '')
    else:
        when = '%s min (planned)' % meta['minutes'] if meta.get('minutes') else 'not set'
    out = ['# %s' % plain(meta.get('title') or slides[0]['title']), '',
           'Total time: %s. %d slides.' % (when, len(slides))]
    for n, s in enumerate(slides, 1):
        out += ['', '## %d. %s' % (n, plain(s['title'])), '']
        if seconds_of(s):
            out += ['Time: %s' % clock(seconds_of(s)), '']
        out.append(s['notes'].strip().replace('\n', '\n\n') or '(no notes)')
    return '\n'.join(out) + '\n'


def notes(a, deck):
    d = Deck(deck, a.file)
    out = d.out(a.out, '-notes.md')
    if out.resolve() == Path(a.file).resolve():
        raise deck.Problem('the output would overwrite the text. Name another file with -o.')
    data = script(d.data).encode('utf-8')
    save(deck, out, data)
    print('%s  %s, notes of %d slides' % (out, size_of(len(data)), len(d.slides)))
    return 0


def pptx(a, deck):
    import pptx_file
    d = Deck(deck, a.file)
    out = d.out(a.out, '.pptx')
    shots = [data for _, data in pictures(d, range(1, len(d.slides) + 1), PX_W * 2, PX_H * 2)]
    data = pptx_file.make(d.data, shots)
    save(deck, out, data)
    print('%s  %s, %d slides with notes' % (out, size_of(len(data)), len(shots)))
    return 0


def run(a, deck):
    import chrome
    try:
        return {'png': png, 'pdf': pdf, 'pptx': pptx, 'notes': notes}[a.do](a, deck)
    except chrome.NoBrowser:
        raise deck.Problem('%s needs Chrome or Edge and none was found. Install one, or set CHROME_PATH.' % a.do)
    except chrome.PageError as exc:
        raise deck.Problem('the browser failed: %s. Run again.' % str(exc)[:200])
