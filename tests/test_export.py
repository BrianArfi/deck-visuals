# python-ok: public skill, runs on strangers' machines with no build step; plugin directories reject binaries
"""png, pdf, pptx, notes and the presenter window."""
import io
import json
import posixpath
import re
import struct
import sys
import time
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest

SKILL = Path(__file__).resolve().parent.parent / 'skills' / 'deck-visuals'
sys.path.insert(0, str(SKILL / 'scripts'))
import chrome  # noqa: E402
import deck  # noqa: E402
import export  # noqa: E402

TEXT = '''---
title: Handover
---
# A handover costs a lead 25 minutes
@statement
25 minutes lost
> Open with <the> story & pause.
time: 30

# Three steps fix it
@flow
- Write | one note
- Send | before six
- Read | at seven
time: 45

# We ask for one decision
@points
- Try it for two weeks
- Measure the minutes
- Decide in March
time: 20
'''


def have_browser():
    try:
        chrome.find_browser()
        return True
    except chrome.NoBrowser:
        return False


browser = pytest.mark.skipif(not have_browser(), reason='no Chrome or Edge on this machine')


@pytest.fixture(scope='module')
def built(tmp_path_factory):
    md = tmp_path_factory.mktemp('export') / 'talk.md'
    md.write_text(TEXT, encoding='utf-8')
    page, _ = deck.render(TEXT, md.parent)
    md.with_suffix('.html').write_text(page, encoding='utf-8')
    return md


def run(capsys, *argv):
    code = deck.main([str(a) for a in argv])
    out = capsys.readouterr()
    return code, (out.out + out.err).strip()


def png_size(data):
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    return struct.unpack('>II', data[16:24])


def test_notes(built, capsys, tmp_path):
    out = tmp_path / 'n.md'
    code, line = run(capsys, 'notes', built, '-o', out)
    text = out.read_text(encoding='utf-8')
    assert code == 0 and str(out) in line and '\n' not in line
    assert 'Total time: 1:35. 3 slides.' in text
    assert '## 1. A handover costs a lead 25 minutes' in text and 'Time: 0:30' in text
    assert 'Open with <the> story & pause.' in text


def test_notes_keep_what_a_person_wrote(built, capsys, tmp_path):
    out = tmp_path / 'n.md'
    assert run(capsys, 'notes', built, '-o', out)[0] == 0
    assert run(capsys, 'notes', built, '-o', out)[0] == 0  # not touched by anyone: written again
    out.write_bytes(out.read_bytes().replace(b'\n', b'\r\n'))
    assert run(capsys, 'notes', built, '-o', out)[0] == 0  # git may change the line ends
    mine = out.read_text(encoding='utf-8').replace('Open with', 'Smile, then open with')
    out.write_text(mine, encoding='utf-8')
    code, line = run(capsys, 'notes', built, '-o', out)
    assert code == 2 and 'changes made by hand' in line and out.read_text(encoding='utf-8') == mine
    assert run(capsys, 'notes', built, '-o', out, '--force')[0] == 0
    assert 'Smile' not in out.read_text(encoding='utf-8')
    out.write_text('my own file', encoding='utf-8')
    assert run(capsys, 'notes', built, '-o', out)[0] == 2


def test_bad_input(built, capsys, tmp_path):
    (tmp_path / 'old.html').write_text('<html></html>', encoding='utf-8')
    code, line = run(capsys, 'notes', tmp_path / 'old.html')
    assert code == 2 and 'deck.py' in line
    code, line = run(capsys, 'png', built, '--slides', '2-9')
    assert code == 2 and '1 to 3' in line
    assert export.pick(deck, '2,1-2', 3) == [2, 1]


def test_file_open_elsewhere(built, capsys, tmp_path, monkeypatch):
    def locked(*_):
        raise PermissionError(13, 'locked')
    monkeypatch.setattr(export.os, 'replace', locked)
    code, line = run(capsys, 'notes', built, '-o', tmp_path / 'n.md')
    assert code == 2 and 'open in another program' in line
    assert not list(tmp_path.iterdir())


def check_pptx(data, count):
    z = zipfile.ZipFile(io.BytesIO(data))
    names = set(z.namelist())
    assert z.testzip() is None
    for n in names:
        if n.endswith(('.xml', '.rels')):
            ET.fromstring(z.read(n))
    types = ET.fromstring(z.read('[Content_Types].xml'))
    listed = {t.get('PartName', '').lstrip('/') for t in types}
    assert listed - {''} <= names
    assert {n for n in names if n.endswith('.xml') and n != '[Content_Types].xml'} <= listed
    for n in names:
        if n.endswith('.rels'):
            base = posixpath.dirname(posixpath.dirname(n))
            for r in ET.fromstring(z.read(n)):
                assert posixpath.normpath(posixpath.join(base, r.get('Target'))) in names, (n, r.get('Target'))
    for i in range(1, count + 1):
        assert 'ppt/notesSlides/notesSlide%d.xml' % i in names
    assert 'ppt/slides/slide%d.xml' % (count + 1) not in names
    return z


@browser
def test_pptx(built, capsys, tmp_path):
    out = tmp_path / 't.pptx'
    code, line = run(capsys, 'pptx', built, '-o', out)
    assert code == 0, line
    z = check_pptx(out.read_bytes(), 3)
    assert png_size(z.read('ppt/media/slide1.png')) == (2560, 1440)
    first = z.read('ppt/slides/slide1.xml').decode('utf-8')
    assert 'descr="A handover costs a lead 25 minutes"' in first
    assert first.index('type="title"') < first.index('<p:pic>')
    assert 'Open with &lt;the&gt; story &amp; pause.' in z.read('ppt/notesSlides/notesSlide1.xml').decode('utf-8')


@browser
def test_png(built, capsys, tmp_path):
    code, line = run(capsys, 'png', built, '--slides', '1,3', '--size', '960x540', '-o', tmp_path / 'p')
    assert code == 0, line
    assert sorted(p.name for p in (tmp_path / 'p').iterdir()) == ['slide-01.png', 'slide-03.png']
    assert png_size((tmp_path / 'p' / 'slide-01.png').read_bytes()) == (960, 540)
    code, line = run(capsys, 'png', built, '--sheet', '-o', tmp_path / 's.png')
    assert code == 0 and png_size((tmp_path / 's.png').read_bytes())[0] == 1368


@browser
@pytest.mark.parametrize('flags', [[], ['--notes']])
def test_pdf(built, capsys, tmp_path, flags):
    out = tmp_path / 't.pdf'
    code, line = run(capsys, 'pdf', built, '-o', out, *flags)
    assert code == 0 and '3 pages' in line, line
    data = out.read_bytes()
    assert len(re.findall(rb'/Type\s*/Page\b', data)) == 3
    assert re.search(rb'/MediaBox\s*\[0 0 (959\.\d+|960) 5(39\.\d+|40)', data)
    assert b'/Font' in data                      # real text, not a picture


def wait(tab, js):
    end = time.monotonic() + 8
    while not tab.eval(js):
        assert time.monotonic() < end, 'never true: ' + js
        time.sleep(.05)


def press(tab, key):
    tab.eval('document.body.dispatchEvent(new KeyboardEvent("keydown",{key:%s,bubbles:true}))' % json.dumps(key))


def popup(br):
    end = time.monotonic() + 8
    while time.monotonic() < end:
        for t in br.command('Target.getTargets')['targetInfos']:
            if t['type'] == 'page' and '?presenter' in t['url']:
                tab = chrome.Tab(br, t['targetId'], 'ws://127.0.0.1:%d/devtools/page/%s' % (br.port, t['targetId']), 20)
                wait(tab, '!!document.querySelector(".dvp-notes")')
                return tab
        time.sleep(.05)
    raise AssertionError('no presenter window')


@browser
def test_presenter(built):
    with chrome.Browser(timeout=20) as br:
        main = br.tab()
        main.goto(built.with_suffix('.html').resolve().as_uri())
        main.eval('DECK.ready')
        main.eval('window.realOpen = window.open; window.open = () => null')
        press(main, 'p')
        assert 'blocked' in main.eval('document.querySelector(".dv-toast").textContent')
        wait(main, '!document.querySelector(".dv-toast")')
        main.eval('window.open = window.realOpen')

        press(main, 'p')
        side = popup(br)
        side.size(1100, 700)
        assert 'Open with' in side.eval('document.querySelector(".dvp-notes").textContent')
        press(main, 'ArrowRight')
        wait(side, 'DECK.cur === 1')
        assert side.eval('document.querySelector(".dvp-where").textContent') == 'Slide 2 of 3'
        assert side.eval('getComputedStyle(DECK.cells[2]).visibility') == 'visible'       # the next slide
        press(side, 'ArrowRight')
        wait(main, 'DECK.cur === 2')

        # behind the plan turns the timer amber
        assert not side.eval('!!document.querySelector(".dvp-elapsed.late")')
        side.eval('const real = Date.now; Date.now = () => real() + 600000')
        wait(side, '!!document.querySelector(".dvp-elapsed.late")')

        # a reload of either side finds the other again
        side.goto(side.eval('location.href'))
        wait(side, '!!document.querySelector(".dvp-notes") && DECK.cur === 2')
        main.goto(main.eval('location.href'))
        main.eval('DECK.ready')
        side.eval('new Promise(r => setTimeout(r, 900))')
        press(main, 'Home')
        wait(side, 'DECK.cur === 0')
        press(side, 'ArrowRight')
        wait(main, 'DECK.cur === 1')

        br.command('Target.closeTarget', targetId=side.id)
        press(main, 'ArrowRight')
        assert main.eval('DECK.cur') == 2 and main.eval('document.body.classList.contains("show")')
        assert not main.eval('!!document.querySelector(".dvp, .dv-toast")') and not main.logs

        # the window's own words follow lang:
        page, _ = deck.render(TEXT.replace('---\n', '---\nlang: id\n', 1), built.parent)
        other = built.with_name('id.html')
        other.write_text(page, encoding='utf-8')
        main.goto(other.resolve().as_uri() + '?presenter&still')
        wait(main, '!!document.querySelector(".dvp-notes")')
        assert main.eval('document.querySelector(".dvp button").textContent') == 'Ulang waktu'
        assert main.eval('document.querySelector(".dvp-where").textContent') == 'Slide 1 dari 3'


def test_no_browser_is_one_line_and_exit_3(tmp_path, monkeypatch, capsys):
    md = tmp_path / 'talk.md'
    md.write_text(TEXT, encoding='utf-8')
    monkeypatch.setenv('CHROME_PATH', str(tmp_path / 'nothing.exe'))
    for command in ('png', 'pdf', 'pptx'):
        code, out = run(capsys, command, md)
        assert code == 3
        assert 'CHROME_PATH' in out and len(out.splitlines()) == 1
