#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path

PLACEHOLDER_RE = re.compile(r'__[^_]+(?:_[^_]+)*__')
REQUIRED = [
    'openclaw.template.json',
    'DEPLOYMENT-CHECKLIST.md',
    'workspace/AGENTS.md',
    'workspace-collector/AGENTS.md',
    'workspace-creator/AGENTS.md',
    'workspace-designer/AGENTS.md',
    'workspace-developer/AGENTS.md',
    'workspace-marketer/AGENTS.md',
]
VAULT_REQUIRED = [
    '01-灵感与素材库/README.md',
    '02-选题池/README.md',
    '03-内容工厂/README.md',
    '04-视觉素材/README.md',
    '05-成品待发布/README.md',
    '06-已发布归档/README.md',
    '07-数据复盘/README.md',
    '_系统/README.md',
]


def main() -> None:
    if len(sys.argv) != 2:
        print('Usage: validate_config.py /path/to/output-root')
        raise SystemExit(2)

    root = Path(sys.argv[1]).expanduser().resolve()
    missing = [p for p in REQUIRED if not (root / p).exists()]
    if missing:
        print('MISSING:')
        for item in missing:
            print('-', item)
        raise SystemExit(1)

    # Try to infer vault path from symlink if present; otherwise skip vault validation.
    vault_candidates = []
    main_vault_link = root / 'workspace' / 'obsidian-vault'
    if main_vault_link.exists() and main_vault_link.is_symlink():
        vault_candidates.append(main_vault_link.resolve())

    for vault in vault_candidates:
        missing_vault = [p for p in VAULT_REQUIRED if not (vault / p).exists()]
        if missing_vault:
            print('VAULT_MISSING:')
            for item in missing_vault:
                print('-', item)
            raise SystemExit(1)

    config = (root / 'openclaw.template.json').read_text(encoding='utf-8')
    placeholders = sorted(set(PLACEHOLDER_RE.findall(config)))
    print('Validation OK')
    print('Placeholders still requiring manual fill:')
    for item in placeholders:
        print('-', item)


if __name__ == '__main__':
    main()
