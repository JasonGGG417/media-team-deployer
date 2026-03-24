# Example Deployment Config

## 示例：自媒体创作组

```bash
python3 scripts/init_team.py \
  --output-root ~/openclaw-media-team \
  --vault-path ~/Documents/Obsidian/自媒体创作组 \
  --team-name "自媒体创作组" \
  --preset media \
  --link-vault
```

生成后：
1. 编辑 `~/openclaw-media-team/openclaw.template.json`
2. 填写所有 `__PLACEHOLDER__`
3. 重命名为 `openclaw.json` 并移动到 `~/.openclaw/`
4. 启动：`openclaw gateway start`

---

## 示例：跨境电商团队

```bash
python3 scripts/init_team.py \
  --output-root ~/openclaw-ecommerce-team \
  --vault-path ~/Documents/Obsidian/跨境电商 \
  --team-name "跨境电商团队" \
  --preset ecommerce \
  --link-vault
```

重点配置：
- 七蛋（营销）需要额外配置广告平台 API
- 六蛋（开发）需要配置选品工具 / 数据抓取 skills

---

## 示例：研究型团队

```bash
python3 scripts/init_team.py \
  --output-root ~/openclaw-research-team \
  --vault-path ~/Documents/Obsidian/研究库 \
  --team-name "研究团队" \
  --preset research \
  --link-vault
```

重点配置：
- 三蛋（采集）需要配置学术数据库 / RSS 源
- 四蛋（分析）推荐使用 Claude Opus 长上下文模型
