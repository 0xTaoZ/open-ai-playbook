# 每日海外开源 AI 速报

> 本栏目每日追踪 **GitHub Trending、Hacker News、Reddit 与海外 AI 开发者社区**，过滤掉标题党与卖课噪音，只挑**真正能落地、代码开源、立刻能提效**的干货翻译整理成中文。  
> ⭐ 建议给本仓库点个 **Star** 或 **Watch → Releases**，每天最新速报也会同步推送到社区飞书群！

---

## 2026-12-12 · 创刊号

### 1. HN 热议：Agent Skills（`SKILL.md`）vs MCP，到底什么时候该用哪个？
- **一句话看懂**：海外开发者围绕 Claude Code / Codex / Cursor 的扩展方式展开激辩，社区最新共识已经很清晰——**轻量工作流和个人/团队 SOP 优先写 `SKILL.md`**（灵活、零运维）；**涉及数据库、敏感 API 权限边界和持久后台连接才上 MCP**。
- **实测避坑**：多位一线作者实测指出，**`SKILL.md` 写得越啰嗦，模型越容易“指令噪音”走神**；反而是简短、明确的硬约束（必须做什么 / 绝对不能做什么）命中率最高。
- **对你有什么用**：立刻把你每周重复干 3 次的事（做 PPT 大纲、写周报、Code Review）写成一份 50 行以内的 `SKILL.md`（模板见本手册 [第 06 章](../03-精选开源Skills清单/README.md)）。

### 2. 社区 Skills 爆炸后，“Skill 层安全扫描与提示词防线”成新热点
- **一句话看懂**：随着大家疯狂装第三方开源 Skills 和 MCP 插件，GitHub 和安全圈涌现出大量聚焦 **Skill 层审计、污点扫描与提示词注入检测** 的轻量化开源工具，专门解决“常规补丁只检查外层依赖、却漏掉 Skill 层规则”的盲区。
- **配套开源工具**：如果你是学生党或红队/安全研究方向，在用 DeepSeek / DSH 时遇到 Skill 层死板规则或需要做扫描加固，可以直接试试零依赖开源工具 **[`0xTaoZ/dsh-aegis`](https://github.com/0xTaoZ/dsh-aegis)**。

### 3. 本地优先（Local-First）检索正在取代“无脑塞满上下文”
- **一句话看懂**：GitHub Trending 近期涌现多款代码库图谱与本地索引工具（如 `code-review-graph` 等），核心思路一致——**别再把几万行旧聊天和无关代码一股脑塞给大模型**，先在本地毫秒级索引召回相关片段，既省钱又提准。
- **配套开源工具**：想跨 Claude Code / Codex / Gemini CLI / Cursor 共享历史会话记忆且大幅省额度，可以直接用开源的 **[`0xTaoZ/brain-recall`](https://github.com/0xTaoZ/brain-recall)**（Raw-RAG 双层记忆，100 轮长对话实测省约 **80.9% Token**）。

### 4. 从“单窗口聊天写代码”转向“多 Agent 并行协作与自动接力”
- **一句话看懂**：海外高阶开源玩家已经不再守着单个对话框等一个模型从头写到尾，而是让不同模型分工（架构 / 编码 / 交叉 Review），并在某家模型触发限额时无缝切到下一家继续跑。
- **配套开源工具**：macOS 用户可以直接免费下载开源的 **[`0xTaoZ/onebrain-rooms`](https://github.com/0xTaoZ/onebrain-rooms)**，把本机已有的 Claude、Codex、Gemini、DeepSeek 拉进同一个本地群聊协作，不碰 API Key、限额自动换家接力。

---

> 💡 **明日预告 & 投稿**：如果你在海外社区或 GitHub 刷到特别好用的免费开源 AI 工具 / Skill，欢迎直接提 Issue 或 PR 投稿，署你自己的名字收录进下一期速报！
