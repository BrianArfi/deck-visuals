# python-ok: public skill, runs on strangers' machines with no build step; plugin directories reject binaries
import json
import re
import subprocess
import sys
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


def test_no_long_dashes():
    for f in FILES:
        if f.suffix in ('.py', '.md') or (f.parent.name == 'assets' and f.suffix in ('.js', '.css')):
            assert not re.search('[\u2013\u2014]', f.read_text(encoding='utf-8').replace("'\\u2014'", '')), f


SKILL = ROOT / 'skills/deck-visuals'


def test_directory_rules():
    for f in FILES:
        if f.suffix not in ('.png', '.gif', '.jpg'):
            assert b'\0' not in f.read_bytes(), f
        assert f.name != '.gitmodules'
    assert 'export-ignore' not in (ROOT / '.gitattributes').read_text(encoding='utf-8')
    for name in ('plugin.json', 'marketplace.json'):
        assert '..' not in (ROOT / '.claude-plugin' / name).read_text(encoding='utf-8')


def test_skill_md_size_and_frontmatter():
    text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
    assert len(text.encode('utf-8')) <= 4800
    assert re.search(r'^name: (.+)$', text, re.M).group(1) == SKILL.name
    assert len(re.search(r'^description: (.+)$', text, re.M).group(1)) <= 480


def test_paths_in_skill_md_exist():
    text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
    for path in re.findall(r'(?:SKILL_DIR/|`)((?:scripts|references|assets)/[\w.-]+)', text):
        assert (SKILL / path).is_file(), path


def test_the_example_in_skill_md_builds_clean(tmp_path):
    text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
    (tmp_path / 'deck.md').write_text(text.split('```\n', 1)[1].split('```')[0], encoding='utf-8')
    run = deck('build', 'deck.md', cwd=tmp_path)
    assert run.returncode == 0 and ('check: clean' in run.stdout or 'no browser' in run.stdout), run.stdout


def test_examples_have_no_problem(tmp_path):
    names = sorted(p.name for p in (ROOT / 'examples').glob('*.md'))
    assert names == ['lesson.md', 'relay.md', 'status-update.md']
    for name in names:
        run = deck('build', str(ROOT / 'examples' / name), '-o', str(tmp_path / (name + '.html')), cwd=tmp_path)
        assert run.returncode == 0 and ('check: clean' in run.stdout or 'no browser' in run.stdout), run.stdout


def deck(*args, cwd):
    return subprocess.run([sys.executable, str(SKILL / 'scripts/deck.py'), *args], cwd=cwd,
                          capture_output=True, text=True, encoding='utf-8', timeout=120)


def test_help_works_from_another_folder(tmp_path):
    assert deck('--help', cwd=tmp_path).returncode == 0


def test_evals():
    data = json.loads((ROOT / 'evals/evals.json').read_text(encoding='utf-8'))
    assert data['skill_name'] == SKILL.name and 6 <= len(data['evals']) <= 10


def test_install_marks_and_relative_links():
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    assert '<!-- install:start -->' in readme and '<!-- install:end -->' in readme
    for md in [ROOT / 'README.md', *(ROOT / 'docs').rglob('*.md')]:
        for link in re.findall(r'\]\((?!https?:|#|mailto:)([^)#]+)', md.read_text(encoding='utf-8')):
            assert (md.parent / link).exists(), (md.name, link)
