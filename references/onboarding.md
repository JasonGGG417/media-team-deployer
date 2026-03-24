# Onboarding Guide

## 安装完成后，第一天怎么启动团队

---

### 第一步：填写配置（10 分钟）

打开 `openclaw.template.json`，把所有 `__PLACEHOLDER__` 替换成真实值：

| 占位符 | 填什么 |
|---|---|
| `__PRIMARY_BASE_URL__` | 你的 API 中转地址，如 `https://hongmacc.com/api` |
| `__PRIMARY_API_KEY__` | 对应 API Key |
| `__PRIMARY_MODEL_ID__` | 如 `claude-opus-4-6` |
| `__SECONDARY_BASE_URL__` | 第二套 provider 地址，如 `https://hongmacc.com/openai/v1` |
| `__SECONDARY_API_KEY__` | 对应 API Key |
| `__SECONDARY_MODEL_ID__` | 如 `gpt-5.4` |
| `__FEISHU_DEFAULT_APP_ID__` | 飞书主账号 App ID |
| `__FEISHU_DEFAULT_APP_SECRET__` | 飞书主账号 App Secret |
| 其余飞书账号 | 各 agent 独立飞书机器人的 App ID / Secret |

填完后把文件重命名为 `openclaw.json` 并放到 `~/.openclaw/` 目录。

---

### 第二步：启动 OpenClaw（5 分钟）

```bash
openclaw gateway start
```

验证各 agent 是否在线：

```bash
openclaw status
```

---

### 第三步：初始化二蛋（主管）

在飞书或终端向二蛋发送：

> 你好，我是老板。请读取你的 AGENTS.md / SOUL.md / USER.md，然后告诉我你准备好了。

二蛋回复后，说明主管已就绪。

---

### 第四步：启动三蛋（采集）

向二蛋发送：

> 叫三蛋开始第一次采集，把今天的热点素材入库。

---

### 第五步：启动第一篇文章

向二蛋发送：

> 我们今天写一篇关于 [主题] 的文章，请和四蛋开始选题讨论。

---

### 第六步：配置 Cron（可选）

在 OpenClaw 中配置定时任务：

- 三蛋采集：`0 */3 * * *`（每 3 小时）
- 二蛋晨检：`0 9 * * *`
- 二蛋日报：`0 23 * * *`

---

## 常见问题

**Q: agent 没有回复怎么办？**
检查 `openclaw status`，确认 gateway 在运行，飞书 webhook 已配置。

**Q: 飞书消息发不出去？**
确认 App ID / Secret 正确，飞书机器人已加入目标群或开启单聊权限。

**Q: 四蛋只聊天不落文件？**
在 AGENTS.md 里加一条硬约束：「每次讨论结束必须落 Markdown 文件到 03-内容工厂」。
