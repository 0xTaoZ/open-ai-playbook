# 每日海外开源 AI 速报

本栏目由社区维护者的多 Agent 工作流持续追踪整理，聚焦**真正能落地、代码开源、能提效**的新工具、新 Skills 和实战技巧，过滤掉标题党和焦虑贩卖。

---

## 2026-12-06 · 创刊号

### 1. 飞书官方推出 AI 原生命令行 `lark-cli` + `lark-openapi-mcp`
- **一句话看懂**：飞书官方直接开源了面向人类与 AI Agent 的统一 CLI 工具（`npm install -g @larksuite/cli`），内置 200+ 命令与 20+ Agent Skills，支持结构化输出，直接把飞书云文档、知识库、多维表格和群机器人无缝接入 Claude Code / Codex 等 Agent 工作流。
- **适合谁**：用飞书沉淀知识库、做社群自动化、想让 AI 自动写文档/同步多维表格的人。
- **项目地址**：[larksuite/cli](https://github.com/larksuite/cli)

### 2. Agent Skills（`SKILL.md`）成为跨工具通用能力标准
- **一句话看懂**：比起写越来越长、越来越难维护的巨型系统提示词，越来越多开发者把细分能力封装成独立的 `SKILL.md` 文件夹按需加载——一份写好的 Skill 可以在 Claude Code、Codex、Cursor 等多款工具之间直接复用。
- **实用建议**：把自己每周重复干 3 次以上的任务（写周报、做 PPT 大纲、代码审查、社媒出图）写成一份简短的 `SKILL.md`，立刻就能省下大量重复沟通成本。

### 3. 本地多 Agent 协作 + 共享记忆成为重度开发刚需
- **一句话看懂**：单一模型订阅经常面临限额波动与长对话遗忘，社区趋势正在转向「本地复用已有订阅 + 断额自动换家 + 独立本地记忆库」，既不额外烧高价 API 账单，又能把个人记忆数据 100% 留在自己电脑上。
- **开源参考**：[OneBrain Rooms](https://github.com/0xTaoZ/onebrain-rooms) / [brain-recall](https://github.com/0xTaoZ/brain-recall)
