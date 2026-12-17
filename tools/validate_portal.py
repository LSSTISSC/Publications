#!/usr/bin/env python3
"""Static check of the ISSC publication portal. Run: python3 tools/validate_portal.py"""
from pathlib import Path
import re, sys
ROOT = Path(__file__).resolve().parents[1]
MANDATORY = [
    'README.md', 'REVIEW_PROTOCOL.md', 'ROLE_INSTRUCTIONS.md',
    'AUTHOR_HANDOFF.md', 'ASYNC_EXERCISE_GUIDE.md',
    'EXERCISE_RUNBOOK.md', 'CONVERT_TO_MARKDOWN.md', 'DEBRIEF_CHECKLIST.md',
    'Publications/summary_doc_template.md',
    '.github/ISSUE_TEMPLATE/new-publication.md',
    '.github/PULL_REQUEST_TEMPLATE/new_paper.md',
    '.github/PULL_REQUEST_TEMPLATE/new_software.md',
    '.github/pull_request_template.md',
    '.github/labels.yml', '.github/workflows/labels.yml',
]
errors=[]
for name in MANDATORY:
    if not (ROOT/name).is_file(): errors.append('Missing: '+name)
for path in ROOT.rglob('*.md'):
    text=path.read_text(encoding='utf-8')
    # Ignore code fences; check markdown link targets that are relative paths.
    text=re.sub(r'```.*?```', '', text, flags=re.S)
    for link in re.findall(r'(?<!!)\[[^]]+\]\(([^)]+)\)',text):
        target=link.split('#')[0].strip().split(' ')[0]
        if not target or target.startswith(('https://','http://','mailto:','?', '#','<')):continue
        # Publication sample paths with <> and literal variables are not links.
        if not (path.parent/target).exists(): errors.append(f'Broken link: {path.relative_to(ROOT)} -> {target}')
if all((ROOT/f).exists() for f in ['.github/labels.yml','.github/workflows/labels.yml']):
    y=(ROOT/'.github/workflows/labels.yml').read_text(encoding='utf-8')
    for phrase in ['ghaction-github-labeler@v6','yaml-file: .github/labels.yml','skip-delete: true']:
        if phrase not in y:errors.append(f'Label Action missing {phrase}')
for name in ['README.md','REVIEW_PROTOCOL.md','ROLE_INSTRUCTIONS.md','AUTHOR_HANDOFF.md']:
    if (ROOT/name).exists():
        text=(ROOT/name).read_text(encoding='utf-8')
        for phrase in ['Handler','Chair']:
            if phrase not in text:errors.append(f'{name} missing {phrase}')
if errors:
    print('FAIL: ISSC portal validation')
    print('\n'.join(' - '+e for e in errors))
    sys.exit(1)
print(f'PASS: {len(MANDATORY)} required files, internal Markdown links and label workflow wiring present.')
