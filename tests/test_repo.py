# python-ok: public skill, runs on strangers' machines with no build step; plugin directories reject binaries
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [ROOT / p for p in subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True,
                                          check=True).stdout.split('\n') if p and (ROOT / p).is_file()]


def test_version_in_step():
    want = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
    plugin = json.loads((ROOT / '.claude-plugin/plugin.json').read_text(encoding='utf-8'))
    market = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text(encoding='utf-8'))
    cli = re.search(r"VERSION = '([^']+)'", (ROOT / 'skills/deck-visuals/scripts/deck.py').read_text(encoding='utf-8'))
    assert plugin['version'] == want == cli.group(1)
    assert all(p.get('version', want) == want for p in market['plugins'])


def test_small_text_files_and_no_links():
    for f in FILES:
        assert not f.is_symlink()
        if f.suffix not in ('.png', '.gif', '.jpg'):
            assert f.stat().st_size < 256 * 1024, f


def test_no_private_paths_or_addresses():
    bad = re.compile(r'/home/|C:\\Users|@gmail|sk-[A-Za-z0-9]{20}|ghp_[A-Za-z0-9]{20}')
    for f in FILES:
        if f.suffix in ('.py', '.js', '.css', '.json', '.md') and f.name != 'test_repo.py':
            assert not bad.search(f.read_text(encoding='utf-8')), f


def test_no_long_dashes_in_the_new_code():
    for f in FILES:
        if f.suffix == '.py' or (f.parent.name in ('assets', 'references') and f.suffix in ('.js', '.css', '.md')):
            assert not re.search('[\u2013\u2014]', f.read_text(encoding='utf-8').replace("'\\u2014'", '')), f
