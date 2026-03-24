# media-team-deployer

> 一键部署 OpenClaw 多 Agent 自媒体内容工厂团队 🥚

基于真实运行中的自媒体创作组提炼而来。一条命令，生成完整的多 Agent 团队骨架：agent workspace、角色文件、Obsidian 内容工作流、飞书多账号配置模板。

---

## 这是什么

一个 [OpenClaw](https://openclaw.ai) Agent Skill，帮你快速搭建一套：

- **6 个专职 Agent**（总管 + 采集 + 创作 + 设计 + 开发 + 营销）
- **完整的 Obsidian 内容工作流**（素材→选题→初稿→终稿→配图→发布→归档）
- **飞书多账号骨架**（每个 Agent 独立机器人）
- **安全的 OpenClaw 配置模板**（占位符替换，不泄露密钥）

---

## 团队角色

| Agent | 代号 | 职责 |
|---|---|---|
| 🥚 main | 二蛋 | 总管 / 调度 / 质检 / 发布 / 复盘 |
| 🔍 collector | 三蛋 | 全网采集 / 素材整理 / 打标签 |
| ✍️ creator | 四蛋 | 选题 / 大纲 / 初稿 / 终稿 |
| 🎨 designer | 五蛋 | 配图 / 排版 / 成品融合 |
| 💻 developer | 六蛋 | Skill / 工具 / 自动化 |
| 🎯 marketer | 七蛋 | 分发 / 转化 / 数据复盘 |

---

## 内容工作流

```
01-灵感与素材库  ←  三蛋采集入库
        ↓
02-选题池        ←  四蛋提选题 + 二蛋确认
        ↓
03-内容工厂      ←  四蛋+二蛋三轮讨论（大纲→初稿→终稿）
        ↓
04-视觉素材      ←  五蛋配图
        ↓
05-成品待发布    ←  融合后的完整成品
        ↓
06-已发布归档    ←  发布后移入
        ↓
07-数据复盘      ←  日报 / 周报 / 经验总结
```

---

## 快速开始

### 前置要求

- [OpenClaw](https://openclaw.ai) 已安装
- Python 3.8+
- Obsidian（可选，但推荐）
- 飞书开发者账号（可选）

### 1. 下载 Skill

```bash
git clone https://github.com/JasonGGG417/media-team-deployer.git
cd media-team-deployer
```

### 2. 生成团队骨架

```bash
python3 scripts/init_team.py \
  --output-root ~/my-media-team \
  --vault-path ~/Documents/Obsidian/自媒体创作组 \
  --team-name "自媒体创作组" \
  --preset media \
  --link-vault
```

**可用 preset：**

| preset | 适合场景 |
|---|---|
| `media` | 公众号 + 小红书内容工厂（默认） |
| `ecommerce` | 跨境电商内容 + 广告素材 |
| `research` | 行业研究 + 深度报告 |

### 3. 填写配置

打开生成的 `openclaw.template.json`，替换所有 `__PLACEHOLDER__`：

```json
{
  "__PRIMARY_BASE_URL__":  "你的 API 地址",
  "__PRIMARY_API_KEY__":   "你的 API Key",
  "__PRIMARY_MODEL_ID__":  "claude-opus-4-6",
  "__FEISHU_DEFAULT_APP_ID__":     "飞书 App ID",
  "__FEISHU_DEFAULT_APP_SECRET__": "飞书 App Secret"
}
```

填完后重命名为 `openclaw.json`，放到 `~/.openclaw/` 目录。

### 4. 启动

```bash
openclaw gateway start
openclaw status
```

然后在飞书或终端向主管（二蛋）发一条消息，确认团队就绪。

---

## 校验生成结果

```bash
python3 scripts/validate_config.py ~/my-media-team
```

会检查：
- 所有 workspace 目录是否完整
- 各角色文件是否齐全
- 配置中是否有未替换的占位符

---

## 文件结构

```
media-team-deployer/
├── SKILL.md                      # OpenClaw Skill 主文件
├── scripts/
│   ├── init_team.py              # 一键生成团队骨架
│   ├── validate_config.py        # 校验部署产物
│   └── package_skill.sh          # 打包为 .skill 文件
├── references/
│   ├── onboarding.md             # 第一天上手指南
│   ├── example-deploy.md         # 三种场景部署示例
│   ├── team-presets.md           # 团队预设说明
│   ├── ops-sops.md               # 各角色操作规范
│   ├── review-loop.md            # 二蛋+四蛋三轮讨论机制
│   ├── team-architecture.md      # 团队架构设计
│   └── workflow-spec.md          # Vault 目录规范
└── assets/
    └── openclaw.template.json    # 安全配置模板
```

---

## 第一天上手

详见 [`references/onboarding.md`](references/onboarding.md)，六步走完团队启动：

1. **填写配置**（10 分钟）
2. **启动 OpenClaw**
3. **初始化主管**（二蛋）
4. **启动采集**（三蛋）
5. **开始第一篇文章**
6. **配置 Cron 定时任务**（可选）

---

## 常见问题

**Q: 必须用飞书吗？**
不是必须的。飞书配置全部可选，也可以通过终端直接与 Agent 交互。

**Q: 必须用 Obsidian 吗？**
不是必须的。Vault 本质是一个普通文件夹，任何编辑器都能打开。Obsidian 提供更好的可视化体验。

**Q: 六个 Agent 都要开吗？**
不强制。去掉 `openclaw.template.json` 里对应的 agent 配置即可，其余角色照常工作。

**Q: 配置搞好但 Agent 没反应？**
检查 `openclaw status`，确认 gateway 在运行。飞书机器人需要加入目标群或开启单聊权限。

---

## License

MIT

---

> 基于真实运行的自媒体创作组提炼，持续迭代中。
> 欢迎 Issue 和 PR 💪
