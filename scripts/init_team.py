#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROLES = {
    'main': {
        'name': '二蛋',
        'emoji': '🥚',
        'duty': '总管 / 协调调度 / 质量把关 / 发布执行 / 数据复盘',
    },
    'collector': {
        'name': '三蛋',
        'emoji': '🔍',
        'duty': '素材猎手 / 全网采集 / 打标签 / 入库',
    },
    'creator': {
        'name': '四蛋',
        'emoji': '✍️',
        'duty': '创作大师 / 选题 / 大纲 / 初稿 / 终稿',
    },
    'designer': {
        'name': '五蛋',
        'emoji': '🎨',
        'duty': '设计鬼才 / 配图 / 排版 / 成品融合',
    },
    'developer': {
        'name': '六蛋',
        'emoji': '💻',
        'duty': '全栈工程师 / Skill / 工具 / 自动化',
    },
    'marketer': {
        'name': '七蛋',
        'emoji': '🎯',
        'duty': '营销增长 / 分发 / 转化 / 复盘',
    },
}

VAULT_FILES = {
    '01-灵感与素材库/README.md': '# 01-灵感与素材库\n\n存放原始素材、剪报、金句、结构拆解。\n',
    '02-选题池/README.md': '# 02-选题池\n\n存放待讨论选题、角度和价值判断。\n',
    '03-内容工厂/README.md': '# 03-内容工厂\n\n存放大纲、初稿、终稿等创作过程文件。\n',
    '04-视觉素材/README.md': '# 04-视觉素材\n\n存放封面图、正文配图、信息图等。\n',
    '05-成品待发布/README.md': '# 05-成品待发布\n\n存放终稿 + 配图融合后的待发布成品。\n',
    '06-已发布归档/README.md': '# 06-已发布归档\n\n主人确认发布后移入此目录。\n',
    '07-数据复盘/README.md': '# 07-数据复盘\n\n存放日报、周报、数据表现和经验总结。\n',
    '_系统/README.md': '# _系统\n\n存放团队规范、平台规则、模板和 SOP。\n',
    '_系统/平台规范.md': '# 平台规范\n\n- 公众号：长文、结构完整、开头有钩子\n- 小红书：短句、视觉优先、标签策略清晰\n',
    '_系统/团队协作规则.md': '# 团队协作规则\n\n- 二蛋负责调度和质检\n- 四蛋和二蛋走三轮讨论确认\n- 五蛋在终稿稳定后接配图\n- 六蛋只做工具和自动化，不替代创作流程\n',
}

VAULT_DIRS = [
    '01-灵感与素材库/日常灵感剪报',
    '01-灵感与素材库/爆款素材片段',
    '02-选题池',
    '03-内容工厂/大纲挑选区',
    '03-内容工厂/初稿打磨区',
    '03-内容工厂/终稿确认区',
    '04-视觉素材',
    '05-成品待发布',
    '06-已发布归档/公众号',
    '06-已发布归档/小红书',
    '07-数据复盘',
    '_系统/公众号',
    '_系统/小红书',
]

CHECKLIST = '''# DEPLOYMENT-CHECKLIST

## Must fill manually
- provider API keys
- model ids / base URLs
- Feishu app IDs / app secrets
- actual vault path if different
- whether each agent should bind to an account

## Verify
- OpenClaw installed
- vault path exists
- each workspace has AGENTS.md / SOUL.md / USER.md / HEARTBEAT.md / MEMORY.md
- openclaw.template.json placeholders are replaced before production use
- the target machine can access the selected vault path
- if using Feishu, each bot account is separately configured
'''

USER_TEMPLATE = '''# USER.md

- 称呼用户为: 老板
- 时区: Asia/Shanghai
'''

MEMORY_TEMPLATE = '# MEMORY.md\n\n'

HEARTBEAT_TEMPLATES = {
    'main': '# HEARTBEAT.md\n\n- 负责晨检 / 午检 / 晚检 / 日报\n- 无新事项时回复 HEARTBEAT_OK\n',
    'collector': '# HEARTBEAT.md\n\n- 定时巡逻素材源\n- 新素材入库并打标签\n',
    'creator': '# HEARTBEAT.md\n\n- 推进选题 / 大纲 / 初稿 / 终稿\n- 重点避免空转，只汇报实际产出\n',
    'designer': '# HEARTBEAT.md\n\n- 有终稿后再启动配图与融合\n',
    'developer': '# HEARTBEAT.md\n\n- 维护 skill / automation / scripts\n',
    'marketer': '# HEARTBEAT.md\n\n- 跟进分发、数据、转化与反馈\n',
}


def workspace_name(agent_id: str) -> str:
    return 'workspace' if agent_id == 'main' else f'workspace-{agent_id}'


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')


def build_agents_md(agent_id: str, team_name: str) -> str:
    role = ROLES[agent_id]
    extra = {
        'main': '你是总管，负责调度、质检、催办、归档和复盘。',
        'collector': '你的核心任务是采集、保留原始来源、提炼可用素材。',
        'creator': '你的核心任务是选题、大纲、初稿、终稿，不要只聊天不落文件。',
        'designer': '你的核心任务是视觉包装和成品融合，等待稳定文稿后再开工。',
        'developer': '你的核心任务是为团队开发工具、技能和自动化，不直接替代创作岗位。',
        'marketer': '你的核心任务是分发、增长、渠道判断和数据复盘。',
    }[agent_id]
    return f'''# AGENTS.md - {role['name']} {role['emoji']}

## Session Startup
1. 读 `SOUL.md`
2. 读 `USER.md`
3. 读 `memory/YYYY-MM-DD.md`（今天+昨天）
4. 如有 `MEMORY.md` 则读取长期上下文

## 角色定位
- 团队：{team_name}
- 身份：{role['duty']}
- {extra}

## 工作规范
- 先做事，再汇报
- 不写死真实 secrets
- 关键节点向二蛋（main）汇报
- 严格按内容工作流流转，不越权

## 红线
- 不删除生产数据
- 不泄露密钥
- 不擅自改变团队工作流
'''


def build_soul_md(agent_id: str, team_name: str) -> str:
    role = ROLES[agent_id]
    return f'''# SOUL.md

- 名称: {role['name']}
- Emoji: {role['emoji']}
- 团队: {team_name}
- 风格: 中文优先、直接、执行导向
- 职责: {role['duty']}
'''


def create_workspace(root: Path, vault: Path, agent_id: str, team_name: str, link_vault: bool) -> Path:
    ws = root / workspace_name(agent_id)
    ws.mkdir(parents=True, exist_ok=True)
    write_text(ws / 'AGENTS.md', build_agents_md(agent_id, team_name))
    write_text(ws / 'SOUL.md', build_soul_md(agent_id, team_name))
    write_text(ws / 'USER.md', USER_TEMPLATE)
    write_text(ws / 'HEARTBEAT.md', HEARTBEAT_TEMPLATES[agent_id])
    write_text(ws / 'MEMORY.md', MEMORY_TEMPLATE)
    (ws / 'memory').mkdir(exist_ok=True)
    (ws / 'tools').mkdir(exist_ok=True)
    (ws / 'skills').mkdir(exist_ok=True)
    if link_vault:
        link = ws / 'obsidian-vault'
        if link.exists() or link.is_symlink():
            link.unlink()
        link.symlink_to(vault)
    return ws


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--output-root', required=True)
    ap.add_argument('--vault-path', required=True)
    ap.add_argument('--team-name', default='自媒体创作组')
    ap.add_argument('--preset', choices=['media', 'ecommerce', 'research'], default='media', help='team preset')
    ap.add_argument('--link-vault', action='store_true', help='create obsidian-vault symlink in each workspace')
    args = ap.parse_args()

    root = Path(args.output_root).expanduser().resolve()
    vault = Path(args.vault_path).expanduser().resolve()
    skill_root = Path(__file__).resolve().parents[1]

    root.mkdir(parents=True, exist_ok=True)
    vault.mkdir(parents=True, exist_ok=True)

    for rel in VAULT_DIRS:
        (vault / rel).mkdir(parents=True, exist_ok=True)
    for rel, content in VAULT_FILES.items():
        write_text(vault / rel, content)

    created_workspaces = []
    for agent_id in ROLES:
        ws = create_workspace(root, vault, agent_id, args.team_name, args.link_vault)
        created_workspaces.append(str(ws))

    tpl = (skill_root / 'assets' / 'openclaw.template.json').read_text(encoding='utf-8')
    tpl = tpl.replace('__ROOT__', str(root))
    tpl = tpl.replace('__MAIN_WORKSPACE__', str(root / 'workspace'))
    write_text(root / 'openclaw.template.json', tpl)
    write_text(root / 'DEPLOYMENT-CHECKLIST.md', CHECKLIST)
    write_text(root / 'README.md', f'# {args.team_name}\n\nPreset: {args.preset}\n\nSee references/ for onboarding and team-presets.\n')

    print(json.dumps({
        'ok': True,
        'outputRoot': str(root),
        'vaultPath': str(vault),
        'teamName': args.team_name,
        'preset': args.preset,
        'linkVault': args.link_vault,
        'workspaces': created_workspaces,
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
