# Workflow Spec

## Vault skeleton

```text
01-灵感与素材库/
02-选题池/
03-内容工厂/
04-视觉素材/
05-成品待发布/
06-已发布归档/
07-数据复盘/
_系统/
```

## Content pipeline

1. collector saves source material into `01-灵感与素材库/`
2. creator proposes topics in `02-选题池/`
3. creator drafts in `03-内容工厂/`
4. designer creates visuals in `04-视觉素材/`
5. packaged output goes to `05-成品待发布/`
6. published pieces move to `06-已发布归档/`
7. results and lessons go to `07-数据复盘/`

## Metadata guidance

Each article note should carry YAML frontmatter with:
- 标题
- 来源
- 日期 / 创建时间
- 阶段
- 标签
- 平台
- 摘要

## Deployment guidance

Portable templates should never embed:
- real API keys
- real app secrets
- hard-coded home-directory paths
