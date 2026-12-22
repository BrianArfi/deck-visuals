# python-ok: public skill, runs on strangers' machines with no build step; plugin directories reject binaries
import json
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


def slide(kind, most):
    spec, i = CAT[kind], 1 if most else 0
    n = spec['items'][i]
    plus = spec.get('plus', [0, 0])[i]
    out = ['# This title says what the %s slide shows' % kind, '@' + kind]
    if kind == 'compare':
        out.append('columns: ' + ' | '.join(['One', 'Two', 'Three', 'Four'][:4 if most else 2]))
        out += ['- Row %d%s' % (r, ' | yes' * (4 if most else 2)) for r in range(n)]
    elif kind == 'screen':
        out.append('![a screen](%s)' % PNG)
        out += ['- Fact %d' % r for r in range(n)]
    else:
        out += ['- Name%d' % r for r in range(n)]
        if kind == 'before-after' and most:
            plus = 6
        out += ['+ Item%d' % r for r in range(plus)]
    return '\n'.join(out) + '\n'


def text_of(most):
    return '---\ntitle: Stress\n---\n' + '\n'.join(slide(k, most) for k in CAT)


def test_every_scene_has_a_drawer_and_back():
    engine = deck.asset('engine.js')
    import re
    drawers = {a or b for a, b in re.findall(r"^SCENES(?:\.(\w+)|\['([\w-]+)'\]) = function", engine, re.M)}
    assert drawers == set(CAT)


def test_reference_is_current():
    assert deck.REFERENCE.read_text(encoding='utf-8') == deck.reference()


def test_unpack_gives_the_text_back(tmp_path):
    src = tmp_path / 'deck.md'
    src.write_text(text_of(True), encoding='utf-8', newline='\n')
    assert deck.main(['build', str(src), '--no-check']) == 0
    assert deck.main(['unpack', str(tmp_path / 'deck.html'), '-o', str(tmp_path / 'back.md')]) == 0
    assert (tmp_path / 'back.md').read_text(encoding='utf-8') == text_of(True)


@pytest.mark.parametrize('story', sorted(deck.STORIES))
def test_new_story_parses(tmp_path, story):
    assert deck.main(['new', '--for', story, '-o', str(tmp_path / 'd.md')]) == 0
    deck.parse((tmp_path / 'd.md').read_text(encoding='utf-8'))


@pytest.mark.parametrize('theme', ['light', 'dark'])
@pytest.mark.parametrize('most', [False, True], ids=['fewest', 'most'])
def test_layout_is_clean_and_the_overview_keeps_text_in_place(tmp_path, most, theme):
    if not chrome.find_browser():
        pytest.skip('no Chrome or Edge')
    page, _ = deck.render(text_of(most).replace('title: Stress', 'title: Stress\ntheme: ' + theme), tmp_path)
    out = tmp_path / 'd.html'
    out.write_text(page, encoding='utf-8', newline='\n')
    where = '''DECK.slides.map(s => { const S = s.getBoundingClientRect(), k = S.width / 1280;
      return [...s.querySelectorAll('[data-fit]')].map(e => { const r = e.getBoundingClientRect();
        return [(r.left - S.left) / k, (r.top - S.top) / k, r.width / k, r.height / k]; }); })'''
    with chrome.Browser(timeout=30) as br:
        tab = br.tab(1280, 720)
        tab.goto(out.as_uri() + '?still')
        tab.eval('DECK.ready')
        assert tab.eval('DECK.check()') == []
        full = tab.eval(where)
        tab.eval('DECK.mode("grid")')
        grid = tab.eval(where)
    for a, b in zip(full, grid):
        for p, q in zip(a, b):
            assert max(abs(x - y) for x, y in zip(p, q)) < 3
