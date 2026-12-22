# python-ok: public skill, runs on strangers' machines with no build step; plugin directories reject binaries
import base64
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parent.parent / 'skills' / 'deck-visuals'
sys.path.insert(0, str(SKILL / 'scripts'))
import chrome  # noqa: E402
import deck  # noqa: E402

CAT = deck.catalog()['kinds']
PNG = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkaPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=='


DATA_LINES = {
    'numbers': ([], lambda r, n: '- Name%d | detail | from=25 to=%d good=down' % (r, r + 1)),
    'bars': ([], lambda r, n: '- Name%d | %d' % (r, r + 1)),
    'lines': (['x: One | Two | Three'], lambda r, n: '- Name%d | %d %d %d' % (r, 9 + r * 4, 6 + r * 4, 2 + r * 4)),
    'share': (['total: 21'], lambda r, n: '- Name%d | %d' % (r, {2: [11, 10], 3: [6, 7, 8], 6: [1, 2, 3, 4, 5, 6]}[n][r])),
    'timeline': ([], lambda r, n: '- %d Jan | Name%d' % (r + 1, r)),
    'plan': ([], lambda r, n: '- Name%d | %d-%d' % (r, r + 1, r + 2)),
    'table': (['columns: Row | One'], lambda r, n: '- Name%d | %d' % (r, r)),
}


def slide(kind, most, count=None):
    spec, i = CAT[kind], 1 if most else 0
    n = spec['items'][i] if count is None else min(max(count, spec['items'][0]), spec['items'][1])
    plus = spec.get('plus', [0, 0])[i]
    out = ['# This title says what the %s slide shows' % kind, '@' + kind]
    if kind == 'quote':
        out += ['by: Name'] + (['role: Job', '![a face](%s)' % PNG] if most else [])
    elif kind == 'image':
        out.append('![a picture](%s)' % PNG)
    elif kind == 'code':
        out += (['lines: 2,5-7'] if most else []) + ['```python'] + ['x%d = %d' % (r, r) for r in range(14 if most else 1)] + ['```']
    elif kind == 'custom':
        out += ['```svg', '<svg viewBox="0 0 800 300"><text x="400" y="150" text-anchor="middle" font-size="32">Name</text></svg>', '```']
    elif kind == 'end':
        out += ['qr: https://example.com/' + 'a' * 190] + ['- Name%d | detail' % r for r in range(4)] if most else []
    elif kind == 'split':
        out += ['art: clock:25 min'] if not most else ['![a picture](%s)' % PNG]
        out += ['- Point %d' % r for r in range(n)]
    elif kind == 'matrix':
        out += ['across: Low | High', 'up: Rare | Often']
        out += ['- Name%d | x=%d y=%d' % (r, 10 + r * 11, 90 - r * 11) for r in range(n)]
    elif kind == 'funnel':
        out += ['- Name%d | %d' % (r, 90 - r * 9) for r in range(n)]
    elif kind == 'tree':
        out += ['- Name%d' % r for r in range(n)] if most else ['- Name', '  - Child']
    elif kind == 'hub':
        out += ['center: Name', 'rows: One | Two | Three | Four'] if most else ['center: Name']
        out += ['- Name%d | detail' % r for r in range(n)] + ['+ Item%d' % r for r in range(plus)]
    elif kind == 'compare':
        out.append('columns: ' + ' | '.join(['One', 'Two', 'Three', 'Four'][:4 if most else 2]))
        out += ['- Row %d%s' % (r, ' | yes' * (4 if most else 2)) for r in range(n)]
    elif kind == 'screen':
        out.append('![a screen](%s)' % PNG)
        out += ['- Fact %d' % r for r in range(n)]
    elif kind in DATA_LINES:
        head, line = DATA_LINES[kind]
        out += head + [line(r, n) for r in range(n)]
    else:
        out += ['- Name%d' % r for r in range(n)]
        if kind == 'before-after' and most:
            plus = 6
        out += ['+ Item%d' % r for r in range(plus)]
    return '\n'.join(out) + '\n'


def text_of(most):
    return '---\ntitle: Stress\n---\n' + '\n'.join(slide(k, most) for k in CAT)


# title, name, detail, job
RTL = {'ar': ('هذا العنوان يقول ما تعرضه الشريحة', 'الفريق', 'كل يوم عمل', 'مدير'),
       'he': ('הכותרת אומרת מה השקף מראה', 'צוות', 'בכל יום עבודה', 'מנהל')}


def rtl_text(lang, kinds):
    """Every scene once with three or four items and short labels in a right to left language."""
    title, name, detail, job = RTL[lang]
    out = []
    for kind in kinds:
        text = slide(kind, False, 3)
        text = re.sub(r'# This title .*', '# ' + title, text)
        text = re.sub(r'\b(Name|Item|Row|Fact|Point|Child|One|Two|Three|Four|Low|High|Rare|Often)(?![a-z:(])',
                      lambda m: name if m[1] in ('Name', 'Item', 'Row', 'Fact', 'Point', 'Child') else job, text)
        out.append(text.replace('detail', detail).replace('Job', job))
    return '---\nlang: %s\n---\n' % lang + '\n'.join(out)


def test_every_scene_has_a_drawer_and_back():
    engine = deck.asset('engine.js')
    import re
    drawers = {a or b for a, b in re.findall(r"^SCENES(?:\.(\w+)|\['([\w-]+)'\]) = function", engine, re.M)}
    assert drawers == set(CAT)


def test_reference_is_current():
    assert deck.REFERENCE.read_text(encoding='utf-8') == deck.reference()


def test_a_header_may_say_what_it_is(tmp_path, capsys):
    out = tmp_path / 'not there yet' / 'talk.md'
    assert deck.main(['new', '-o', str(out)]) == 0
    text = out.read_text(encoding='utf-8')
    deck.render(text.replace('---\n', '---\ntype: deck\n', 1), tmp_path)
    with pytest.raises(Exception, match='ai-prototype-kit'):
        deck.render(text.replace('---\n', '---\ntype: mockup\n', 1), tmp_path)


def test_unpack_gives_the_text_back(tmp_path):
    src = tmp_path / 'deck.md'
    src.write_bytes((text_of(True)).encode('utf-8'))
    assert deck.main(['build', str(src), '--no-check']) == 0
    assert deck.main(['unpack', str(tmp_path / 'deck.html'), '-o', str(tmp_path / 'back.md')]) == 0
    assert (tmp_path / 'back.md').read_text(encoding='utf-8') == text_of(True)


@pytest.mark.parametrize('story', sorted(deck.STORIES))
def test_new_story_parses(tmp_path, story):
    assert deck.main(['new', '--for', story, '-o', str(tmp_path / 'd.md')]) == 0
    deck.parse((tmp_path / 'd.md').read_text(encoding='utf-8'))


@pytest.fixture(scope='module')
def browser():
    if not chrome.find_browser():
        pytest.skip('no Chrome or Edge')
    with chrome.Browser(timeout=30) as br:
        yield br


@pytest.mark.parametrize('style', deck.STYLES)
@pytest.mark.parametrize('most', [False, True, 'ar', 'he'], ids=['fewest', 'most', 'arabic', 'hebrew'])
def test_layout_is_clean_and_the_overview_keeps_text_in_place(tmp_path, browser, most, style):
    text = rtl_text(most, CAT) if most in RTL else text_of(most)
    page, _ = deck.render(text.replace('---\n', '---\nstyle: %s\ntheme: light\n' % style, 1), tmp_path)
    out = tmp_path / 'd.html'
    out.write_bytes(page.encode('utf-8'))
    where = '''DECK.slides.map(s => { const S = s.getBoundingClientRect(), k = S.width / 1280;
      return [...s.querySelectorAll('[data-fit]')].map(e => { const r = e.getBoundingClientRect();
        return [(r.left - S.left) / k, (r.top - S.top) / k, r.width / k, r.height / k]; }); })'''
    tab = browser.tab(1280, 720)
    tab.goto(out.as_uri() + '?still')
    tab.eval('DECK.ready')
    assert tab.eval('DECK.check()') == []
    theme = 'document.documentElement.dataset.theme="%s"'
    # the layout is the same in both themes, so dark needs the contrast check only
    tab.eval(theme % 'dark')
    assert tab.eval('DECK.check({contrast:true})') == []
    # a custom accent stays readable in both themes
    tab.eval('document.documentElement.setAttribute("data-accent","");'
             'document.documentElement.style.setProperty("--user-accent","#7a3ff2")')
    assert tab.eval('DECK.check({contrast:true})') == []
    tab.eval(theme % 'light')
    assert tab.eval('DECK.check({contrast:true})') == []
    full = tab.eval(where)
    tab.eval('DECK.mode("grid")')
    for a, b in zip(full, tab.eval(where)):
        for p, q in zip(a, b):
            assert max(abs(x - y) for x, y in zip(p, q)) < 3


def test_charts_are_to_scale(tmp_path):
    if not chrome.find_browser():
        pytest.skip('no Chrome or Edge')
    text = """---
title: Scale
---
# The bars show the numbers to scale
@bars
- One | 25
- Two | 1,100
- Three | 0
# The points show the numbers from zero
@lines
x: a | b | c
- One | 8 2 0
- Two | 4 6 1
"""
    page, _ = deck.render(text, tmp_path)
    out = tmp_path / 'd.html'
    out.write_bytes(page.encode('utf-8'))
    with chrome.Browser(timeout=30) as br:
        tab = br.tab(1280, 720)
        tab.goto(out.as_uri() + '?still')
        tab.eval('DECK.ready')
        bars = tab.eval('[...document.querySelectorAll(".bars .fill")].map(e => '
                        '[+e.dataset.v, e.getBoundingClientRect().height / e.parentElement.getBoundingClientRect().height])')
        base = tab.eval('+document.querySelector(".base-line").getAttribute("d").split(" ")[1].split("H")[0]')
        points = tab.eval('[...document.querySelectorAll(".series circle")].map(e => [+e.dataset.v, +e.getAttribute("cy")])')
    assert [v for v, _ in bars] == [25, 1100, 0]
    for value, part in bars:
        assert part == pytest.approx(value / 1100, abs=.005)
    unit = max((base - y) / v for v, y in points if v)
    for value, y in points:
        assert base - y == pytest.approx(value * unit, abs=.01)


@pytest.mark.parametrize('lines, message', [
    ('@share\n- A | 50\n- B | 30', 'add up to 80, not 100'),
    ('@bars\n- A | many\n- B | 2', 'is not a number'),
    ('@lines\nx: a | b\n- A | 1 2 3', 'x: has 2 labels'),
    ('@plan\n- A | 3-1\n- B | 2', 'is not a column or range'),
    ('@funnel\n- A | 3\n- B | 9', 'cannot be bigger'),
    ('@matrix\nacross: a | b\nup: c | d\n- A | x=1 y=2\n- B | x=1 y=200\n- C | x=1 y=2', 'each 0 to 100'),
    ('@tree\n- A\n  - B\n    - C\n      - D', '3 levels'),
    ('@table\ncolumns: A | B\n- x | 1 | 2\n- y | 1', 'this row has 3 cells'),
    ('@code', 'needs a ``` block'),
    ('@code\n```\na\n```\n```\nb\n```', 'one ``` block'),
    ('@code\n```\n' + 'a\n' * 15 + '```', '14 lines at most'),
    ('@code\nlines: 2-4\n```\na\nb\n```', 'inside 1-2'),
    ('@custom', 'needs a ``` block'),
])
def test_wrong_data_is_refused(lines, message):
    with pytest.raises(deck.Problem) as exc:
        deck.parse('# This title says what the slide shows\n' + lines + '\n')
    assert message in str(exc.value)


def test_custom_markup_cannot_run_or_restyle_the_deck_and_long_code_is_reported(tmp_path):
    if not chrome.find_browser():
        pytest.skip('no Chrome or Edge')
    text = """# The drawing cannot touch the other slides
@custom
```html
<style>h2, :root, body .x { color: rgb(255, 0, 0) !important } @keyframes enter { to { opacity: 0 } }
@media screen { * { letter-spacing: 9px } } b { animation: enter 1s }</style>
<script>window.hit = 1</script><img src="nope.png" alt="x" onerror="window.hit = 2">
<svg onload="window.hit = 3"><a href=" JavaScript:window.hit=4"><text y="20">go</text></a></svg>
<b>Drawing</b>
```
# The long line is reported and never cut
@code
```
%s
```
""" % ('value = ' + 'a_long_name + ' * 12)
    page, _ = deck.render(text, tmp_path)
    out = tmp_path / 'd.html'
    out.write_bytes(page.encode('utf-8'))
    with chrome.Browser(timeout=30) as br:
        tab = br.tab(1280, 720)
        tab.goto(out.as_uri() + '?still')
        tab.eval('DECK.ready')
        assert tab.eval('window.hit || 0') == 0
        assert tab.eval('document.querySelectorAll(".custom script, .custom [onerror], .custom [onload], .custom [href]").length') == 0
        colour, spacing = tab.eval('(s => [s.color, s.letterSpacing])(getComputedStyle(document.querySelectorAll("h2")[1]))')
        assert colour != 'rgb(255, 0, 0)' and spacing != '9px'
        css = tab.eval('document.querySelector(".custom style").textContent')
        assert '@keyframes datacustom1-enter' in css and 'animation: 1s ease 0s 1 normal none running datacustom1-enter' in css
        found = tab.eval('DECK.check()')
    assert [p for p in found if p["n"] == 2 and "runs off the slide" in p["msg"]], found


def test_built_in_words_are_complete_for_every_language():
    js = (Path(deck.__file__).parents[1] / 'assets' / 'engine.js').read_text(encoding='utf-8')
    keys = re.search(r"const WORD_KEYS = '([^']+)'", js)[1].split('|')
    assert tuple(keys) == deck.WORD_KEYS
    table = re.search(r'const WORD_TABLE = \{(.*?)\n\};', js, re.S)[1]
    rows = dict(re.findall(r"(\w\w): '([^']*)'", table))
    assert sorted(rows) == sorted('en id ms es pt fr de it nl tr ar he hi ja ko zh'.split())
    for lang, row in rows.items():
        words = row.split('|')
        assert len(words) == len(keys) and all(words) and '{p}' in words[keys.index('step')], lang


@pytest.mark.parametrize('header,seen', [
    ('lang: id', ['Sebelum', 'Sesudah', '40% dari langkah sebelumnya', 'makin rendah makin baik']),
    ('lang: tr', ['önceki adımın %40 kadarı']),
    ('lang: xx', ['Before', '40% of the step before', 'lower is better']),
    ('lang: id\nwords: before=Dulu, after=Kini, step={p}, sisanya hilang', ['Dulu', 'Kini', '40%, sisanya hilang']),
    ('lang: ar', ['\u2066' + '25 min' + '\u2069']),
])
def test_built_in_words_follow_the_language(tmp_path, browser, header, seen):
    text = ('---\n%s\n---\n# The old way costs a full day\n@before-after\n- Phone\n+ App\n'
            '\n# Most people stop at the second step\n@funnel\n- Visit | 100\n- Sign up | 40\n'
            '\n# The wait went down by half\n@numbers\n- Wait | from=60 to=25 min | good=down\n') % header
    text = text.replace('from=60 to=25 min | good=down', 'from="60 min" | to="25 min" | good=down')
    page, _ = deck.render(text, tmp_path)
    (tmp_path / 'd.html').write_bytes(page.encode('utf-8'))
    tab = browser.tab(1280, 720)
    tab.goto((tmp_path / 'd.html').as_uri() + '?still')
    tab.eval('DECK.ready')
    shown = tab.eval('document.getElementById("deck").textContent')
    for word in seen:
        assert word in shown


def opened(tmp_path, browser, text):
    page, _ = deck.render(text, tmp_path)
    (tmp_path / 'd.html').write_bytes(page.encode('utf-8'))
    tab = browser.tab(1280, 720)
    tab.goto((tmp_path / 'd.html').as_uri() + '?still')
    tab.eval('DECK.ready')
    return tab


@pytest.mark.parametrize('lang', ['en', 'ar'])
def test_close_matrix_points_do_not_cover_each_other(tmp_path, browser, lang):
    points = [(50, 50), (51, 51), (52, 49), (50, 48), (49, 52), (96, 97), (95, 95), (3, 2)]
    lines = ''.join('- Option number %d | some words about it | x=%d | y=%d\n' % (i, x, y) for i, (x, y) in enumerate(points))
    tab = opened(tmp_path, browser, '---\nlang: %s\n---\n# Where each of the eight options stands\n@matrix\n'
                 'across: low | high\nup: low | high\n%s' % (lang, lines))
    covered, moved, side = tab.eval('''(() => { const S = DECK.slides[0];
      const all = q => [...S.querySelectorAll(q)].map(e => e.getBoundingClientRect());
      const words = all('.pt .words'), dots = all('.pt i'), hit = (a, b) =>
        a.left < b.right - 1 && a.right > b.left + 1 && a.top < b.bottom - 1 && a.bottom > b.top + 1;
      let n = 0;
      words.forEach((w, i) => { words.forEach((o, j) => { if (j > i && hit(w, o)) n++; });
        dots.forEach((o, j) => { if (j !== i && hit(w, o)) n++; }); });
      const field = S.querySelector('.field').getBoundingClientRect(), axis = S.querySelector('.yaxis').getBoundingClientRect();
      return [n, S.querySelectorAll('.pt .lead').length, field.left - axis.right]; })()''')
    assert covered == 0 and moved > 0
    assert 0 <= side < 60          # the labels of the vertical axis stand beside the axis line
    assert tab.eval('DECK.check()') == []


def test_twelve_flat_tree_nodes_stand_in_two_large_columns(tmp_path, browser):
    tab = opened(tmp_path, browser, '# Twelve teams report to the site\n@tree\n'
                 + ''.join('- Team %d | dock %d\n' % (i, i) for i in range(1, 13)))
    cols, size, tall = tab.eval('''(() => { const l = [...DECK.slides[0].querySelectorAll('.leaf')];
      return [new Set(l.map(e => Math.round(e.getBoundingClientRect().left))).size,
        parseFloat(getComputedStyle(l[0].querySelector('.label')).fontSize), l[0].offsetHeight]; })()''')
    assert cols == 2 and size >= 28 and tall >= 55
    assert tab.eval('DECK.check()') == []


@pytest.mark.parametrize('lines,message', [
    ('@system\n- App\n- Server | vai=sends data', 'there is no "vai=". Write: - Server | via="sends data"'),
    ('@system\n- App\n- Server | via="sends data', 'the quote is never closed. Write: - Server | via="sends data"'),
    ('@plan\n- Build | 1-3 | tone=very bad\n- Ship | 4', 'a value with a space needs quotes. Write: - Build | 1-3 | tone="very bad"'),
    ('@tree\n- Site\n  - Dock\n    - Bay | tone=very bad', '(line 5): tone="very bad" is not known'),
    ('@compare Old way\n- A\n- B', 'line 2: after @compare only key=value pairs. Write: @compare key=value'),
    ('@system\n- App\n- Server | vai=x', 'Did you mean "via"?'),
    ('@numbers\n- Wait | valu="3"', 'Did you mean "value"?'),
    ('@plan\nunti: day\n- A | 1\n- B | 2', 'Did you mean "unit"?'),
    ('@points\n- A | tone=goood\n- B', 'Did you mean "good"?'),
])
def test_a_slip_names_the_line_and_the_fix(lines, message):
    with pytest.raises(deck.Problem) as caught:
        deck.parse('# This title says what the slide shows\n' + lines + '\n')
    assert message in str(caught.value)


@pytest.mark.parametrize('line, detail, attrs', [
    ('Server | via=sends data', '', {'via': 'sends data'}),
    ('Server | icon=mic via=sends data', '', {'icon': 'mic', 'via': 'sends data'}),
    ('Server | icon=mic | holds the list', 'holds the list', {'icon': 'mic'}),
    ('Server | icon=mic, tone=muted', '', {'icon': 'mic', 'tone': 'mute'}),
])
def test_an_attribute_needs_no_quotes_and_no_fixed_place(line, detail, attrs):
    it = deck.parse('# This title says what the slide shows\n@system\n- App\n- %s\n' % line)['blocks'][0]['items'][1]
    assert (it['text'], it['detail'], it['attrs']) == ('Server', detail, attrs)


def test_an_error_brings_the_rules_of_its_scene():
    with pytest.raises(deck.Problem) as caught:
        deck.parse('# One\n@numbers\n- a\n# Two\n@peple\n- Dewi\n# Three\n@compare\n- z | 1\n')
    said = str(caught.value)
    assert said.count('### @') == 2 and '### @people' in said and '**Header' not in said
    assert said.index('Did you mean "people"') < said.index('### @')


def test_the_name_from_another_tool_leads_to_the_right_scene():
    for word, scene in (('cards', 'points'), ('stats', 'numbers'), ('hero', 'title'), ('cta', 'end'), ('gantt', 'plan')):
        with pytest.raises(deck.Problem) as caught:
            deck.parse('# One\n@%s\n- a\n- b\n' % word)
        assert 'Did you mean "%s"?' % scene in str(caught.value) and '### @%s' % scene in str(caught.value)
    also = [w for k in deck.catalog()['kinds'].values() for w in k['also']]
    assert len(also) == len(set(also)) and not set(also) & set(deck.catalog()['kinds'])


@pytest.mark.parametrize('kind', list(CAT))
def test_a_copied_example_builds_with_no_problem_in_both_themes(tmp_path, browser, kind):
    example = CAT[kind]['example']
    for name in re.findall(r'!\[[^\]]*\]\(([^)\s]+)\)', example):     # the reader brings their own pictures
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_bytes(base64.b64decode(PNG.split(',', 1)[1]))
    tab = opened(tmp_path, browser, '# This title says what the slide shows\n@%s\n%s\n' % (kind, example))
    for theme in ('light', 'dark'):
        tab.eval('document.documentElement.dataset.theme="%s"' % theme)
        assert tab.eval('DECK.check()') == []
        assert tab.eval('DECK.check({contrast:true})') == []


def test_a_drawn_window_keeps_its_size_in_the_overview(tmp_path, browser):
    tab = opened(tmp_path, browser, '# Three things side by side here\n@pictures\n- A | x | art=window\n- B | y | art=doc\n')
    width = 'DECK.slides[0].querySelector(".art svg rect").getBoundingClientRect().width / DECK.slides[0].getBoundingClientRect().width'
    full = tab.eval(width)
    tab.eval('DECK.mode("grid")')
    assert abs(tab.eval(width) - full) < .01
