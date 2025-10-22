#!/usr/bin/env python3
"""Secure CI Linter for pipelines"""
import os
import yaml
import json
import argparse
import re

REPORT_FIELDS = ['file','issue','severity','line','remediation']

SECRET_PATTERNS = [
    re.compile(r'(?i)password\s*[:=]\s*.+'),
    re.compile(r'(?i)token\s*[:=]\s*.+'),
    re.compile(r'(?i)secret\s*[:=]\s*.+'),
    re.compile(r'(?i)api[_-]?key\s*[:=]\s*.+')
]

def find_ci_files(path):
    ci_files = []
    for root, _, files in os.walk(path):
        for fn in files:
            if fn.endswith('.yml') or fn.endswith('.yaml'):
                ci_files.append(os.path.join(root, fn))
    return ci_files

def lint_file(file_path):
    issues = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        content = ''.join(lines)
        yaml.safe_load(content)  # basic parse check
    except yaml.YAMLError as e:
        issues.append({'file':file_path,'issue':'YAML syntax error','severity':'HIGH','line':None,'remediation':'Fix syntax error'})
        return issues
    # check each line for secrets
    for idx,line in enumerate(lines,1):
        for pattern in SECRET_PATTERNS:
            if pattern.search(line):
                issues.append({'file':file_path,'issue':'Hardcoded secret detected','severity':'HIGH','line':idx,'remediation':'Remove or encrypt secret'})
        # check for unpinned dependencies in actions
        if 'uses:' in line and '@' not in line:
            issues.append({'file':file_path,'issue':'Unpinned GitHub Action','severity':'MEDIUM','line':idx,'remediation':'Pin to specific commit or tag'})
    return issues

def analyze_repo(path):
    report = []
    ci_files = find_ci_files(path)
    for f in ci_files:
        report += lint_file(f)
    return report

def save_json(report,path):
    with open(path,'w',encoding='utf-8') as f:
        json.dump(report,f,indent=2)

def main():
    parser = argparse.ArgumentParser(description='Secure CI Linter')
    parser.add_argument('--path', required=True, help='Repository path')
    parser.add_argument('--output', default='ci_report.json', help='Output JSON report')
    args = parser.parse_args()
    report = analyze_repo(args.path)
    save_json(report,args.output)
    print(f'Report saved to {args.output}')

if __name__ == '__main__':
    main()
