import tempfile, os
from ci_linter import lint_file

def test_hardcoded_secret(tmp_path):
    f = tmp_path / 'ci.yml'
    f.write_text('password: mypass\ntoken: abc123')
    issues = lint_file(str(f))
    assert any(i['issue']=='Hardcoded secret detected' for i in issues)

def test_unpinned_action(tmp_path):
    f = tmp_path / 'ci.yml'
    f.write_text('uses: actions/checkout')
    issues = lint_file(str(f))
    assert any(i['issue']=='Unpinned GitHub Action' for i in issues)
