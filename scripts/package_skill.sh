#!/usr/bin/env bash
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
PACKAGE_SCRIPT="/opt/homebrew/lib/node_modules/openclaw/skills/skill-creator/scripts/package_skill.py"
VALIDATE_SCRIPT="/opt/homebrew/lib/node_modules/openclaw/skills/skill-creator/scripts/quick_validate.py"

python3 "$VALIDATE_SCRIPT" "$SKILL_DIR"
python3 "$PACKAGE_SCRIPT" "$SKILL_DIR"
