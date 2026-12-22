# python-ok: public skill, runs on strangers' machines with no build step; plugin directories reject binaries
import json
import sys
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parent.parent / 'skills' / 'deck-visuals'
sys.path.insert(0, str(SKILL / 'scripts'))
import chrome  # noqa: E402
import deck  # noqa: E402

URL = 'https://example.com/pilot'
# made with another QR library (python "qrcode", level M, byte mode, mask 1), so this always checks something
KNOWN = [
    '1111111010111010001111111',
    '1000001001001110101000001',
    '1011101011111100101011101',
    '1011101001011110001011101',
    '1011101001001010001011101',
    '1000001011110010001000001',
    '1111111010101010101111111',
    '0000000000000011100000000',
    '1010001100111010100100101',
    '0010000111101101011101011',
    '0110101010100001010011101',
    '1010100100001010100101000',
    '0011101101111001101100001',
    '0010010011001011101100011',
    '1110111110101111111001101',
    '0011000000011000110111000',
    '1110101001101000111110010',
    '0000000011000100100010001',
    '1111111010011110101010001',
    '1000001000001011100010010',
    '1011101001010001111110010',
    '1011101000111100010010110',
    '1011101010110101110111011',
    '1000001000011001111110000',
    '1111111011101000101001001'
]


@pytest.fixture(scope='module')
def tab(tmp_path_factory):
    if not chrome.find_browser():
        pytest.skip('no Chrome or Edge')
    page, _ = deck.render('---\ntheme: dark\n---\n# Join us on this pilot\n@end\nqr: ' + URL + '\n', Path('.'))
    out = tmp_path_factory.mktemp('qr') / 'd.html'
    out.write_text(page, encoding='utf-8', newline='\n')
    with chrome.Browser(timeout=30) as br:
        tab = br.tab(1280, 720)
        tab.goto(out.as_uri() + '?still')
        tab.eval('DECK.ready')
        yield tab


def matrix(tab, text, mask=None):
    return tab.eval('DECK.qr(%s%s)' % (json.dumps(text), '' if mask is None else ',%d' % mask))


def test_known_url_gives_the_known_modules(tab):
    assert [''.join(map(str, row)) for row in matrix(tab, URL)] == KNOWN


def test_every_version_and_mask_matches_another_library(tab):
    qrcode = pytest.importorskip('qrcode')
    for size in (1, 14, 27, 43, 63, 85, 107, 123, 153, 181, 213):   # versions 1 to 10, and the last byte
        text = ('https://x.io/' + 'aB3' * 80)[:size]
        for mask in range(8):
            q = qrcode.QRCode(error_correction=qrcode.ERROR_CORRECT_M, border=0, mask_pattern=mask)
            q.add_data(qrcode.util.QRData(text, mode=qrcode.util.MODE_8BIT_BYTE), optimize=0)
            q.make(fit=True)
            assert matrix(tab, text, mask) == [[int(bool(v)) for v in row] for row in q.get_matrix()], (size, mask)
    assert matrix(tab, 'a' * 214) is None


def test_the_mask_with_the_lowest_penalty_wins(tab):
    encoder = pytest.importorskip('segno.encoder')
    for i in range(12):
        text = 'https://example.org/p/%d/' % (i * 7919) + 'k' * (i * 13)
        tries = [matrix(tab, text, m) for m in range(8)]
        scores = [sum(encoder.mask_scores([bytearray(r) for r in m], len(m), len(m))) for m in tries]
        assert scores[tries.index(matrix(tab, text))] == min(scores), i


def test_a_screenshot_of_the_dark_slide_decodes(tab, tmp_path):
    cv2 = pytest.importorskip('cv2')
    shot = tmp_path / 'end.png'
    tab.shot(shot)
    import numpy
    picture = cv2.imdecode(numpy.frombuffer(shot.read_bytes(), numpy.uint8), cv2.IMREAD_GRAYSCALE)
    assert cv2.QRCodeDetector().detectAndDecode(picture)[0] == URL


def test_a_long_link_is_refused_with_the_fix():
    with pytest.raises(deck.Problem) as exc:
        deck.parse('# Join us on this pilot\n@end\nqr: https://example.com/' + 'a' * 200 + '\n')
    assert '213 at most: use a shorter link' in str(exc.value)
