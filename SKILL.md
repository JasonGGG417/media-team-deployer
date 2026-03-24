---
name: media-team-deployer
description: >
  Bootstrap an OpenClaw multi-agent self-media / content-factory team with one
  command. Generates agent workspaces, role files, Obsidian vault skeleton,
  workflow docs, and a safe openclaw.json template with placeholder secrets.
  Use when the user wants to deploy, clone, productize, templatize, package,
  or one-click set up a content creation team / 自媒体创作组 / 内容工厂 based
  on OpenClaw, Feishu, Obsidian, and multi-agent collaboration.
---

# Media Team Deployer

## Overview

This skill packages a reusable **OpenClaw content-team deployment template**.
It is for creating a fresh multi-agent media team on a new machine or in a new
workspace, not for copying live secrets from an existing environment.

The deployer produces:
- agent workspaces (`main / collector / creator / designer / developer / marketer`)
- role files (`AGENTS.md`, `SOUL.md`, `USER.md`, `HEARTBEAT.md`, `MEMORY.md`)
- an Obsidian vault skeleton for the content pipeline
- a safe `openclaw.template.json` with placeholder secrets and account IDs
- a deployment checklist for the operator

## When to use this skill

Use this skill when the user asks to:
- build or package a **self-media / content factory** team
- one-click deploy an **OpenClaw multi-agent team**
- templatize current agent roles, workflows, and vault structure
- clone an existing content-team setup onto another machine
- productize a multi-agent content workflow into a reusable deployment package

Do **not** use this skill to copy raw secrets, tokens, app secrets, or local
machine-specific absolute paths from a live environment into distributable files.
Always convert them into placeholders or environment variables.

## Workflow

### Step 1 — Confirm deployment scope
Collect the minimum required inputs:
- output root path
- vault path (new folder or existing vault)
- team name
- which roles to include
- whether to create symlinks from workspaces to the vault

If the user does not specify, use safe defaults from `scripts/init_team.py`.

### Step 2 — Generate the team skeleton
Run:

```bash
python3 scripts/init_team.py \
  --output-root /path/to/project-root \
  --vault-path /path/to/obsidian-vault \
  --team-name "自媒体创作组" \
  --preset media \
  --link-vault
```

Available presets: `media` (default), `ecommerce`, `research`.
See `references/team-presets.md` and `references/example-deploy.md` for details.

This creates the workspace folders, vault skeleton, role files, and rendered
OpenClaw config template.

### Step 3 — Review generated TODOs
After generation, open:
- `DEPLOYMENT-CHECKLIST.md`
- `openclaw.template.json`

Confirm that the following are still placeholders:
- provider API keys
- Feishu app IDs / app secrets
- browser / relay credentials
- machine-specific paths if a portable package is desired

### Step 4 — Customize for the target team
If the user wants a specialized team (for example cross-border ecommerce,
公众号, 小红书, or research-heavy teams), edit the generated role files and
references rather than bloating the main `SKILL.md`.

Use these references as needed:
- architecture and roles → `references/team-architecture.md`
- content workflow and folder semantics → `references/workflow-spec.md`
- operating rules and timing → `references/ops-sops.md`
- creator/main review logic → `references/review-loop.md`
- team presets → `references/team-presets.md`
- example deployments → `references/example-deploy.md`
- first-day onboarding → `references/onboarding.md`

### Step 5 — Validate the rendered package
Run:

```bash
python3 scripts/validate_config.py /path/to/project-root
```

Validation checks for:
- missing placeholder replacement reminders
- missing core directories
- missing role files
- invalid / obviously unsafe secrets left in distributable templates

## Rules

- Never package real secrets into distributable assets.
- Prefer placeholders like `__FEISHU_DEFAULT_APP_ID__` over live values.
- Keep the generated structure understandable by humans; this is a productized
  template, not just a backup dump.
- Preserve the real-world workflow order: collection → topic → outline → draft
  → final → visual → ready-to-publish → published archive → review.
- Default to the current content-team roles unless the user asks to remove or
  add agents.

## Resources

### scripts/
- `init_team.py` — create the deployment skeleton
- `validate_config.py` — validate the generated package

### references/
- `team-architecture.md` — role design and responsibilities
- `workflow-spec.md` — vault structure and content pipeline
- `ops-sops.md` — inspection / reporting / execution SOPs
- `review-loop.md` — main + creator three-round review loop

### assets/
- `openclaw.template.json` — safe starter config template
fe starter config template
nfig template
