# Secure CI Linter (secure-ci-linter)

Static security linter for CI/CD pipelines to catch misconfigurations and insecure settings.

Features:
- Checks GitHub Actions, GitLab CI, Jenkins, and generic YAML pipelines
- Detects secrets in CI files, weak permissions, and unpinned dependencies
- Generates JSON and human-readable reports
- Can be integrated as pre-commit or CI step

Install:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Usage:
```bash
python ci_linter.py --path ./repo --output ci_report.json
```

Ethics: Only lint repositories you own or are authorized to audit.
