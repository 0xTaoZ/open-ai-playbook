# 每日海外开源 AI 速报

> 本栏目每日追踪 **GitHub Trending、Hacker News、Reddit 与海外 AI 开发者社区**，过滤掉标题党与卖课噪音，只挑**真正能落地、代码开源、立刻能提效**的干货翻译整理成中文，并附上全部原文/项目直达链接。  
> ⭐ 建议给本仓库点个 **Star** 或 **Watch → Releases**，每天最新速报也会同步推送到社区飞书群！

---

## 2026-12-12 · 创刊号（6 条高能开源精选）

### 1. HN 热议：Agent Skills（`SKILL.md`）vs MCP，到底什么时候该用哪个？
- **一句话看懂**：海外开发者围绕 Claude Code / Codex / Cursor 的扩展方式展开激辩，社区最新共识已经很清晰——**轻量工作流和个人/团队 SOP 优先写 `SKILL.md`**（灵活、零运维）；**涉及数据库、敏感 API 权限边界和持久后台连接才上 MCP**。
- **实测避坑**：多位一线作者实测指出，**`SKILL.md` 写得越啰嗦，模型越容易产生“指令噪音”走神**；反而是简短、明确的硬约束（必须做什么 / 绝对不能做什么）命中率最高。
- **直达链接**：
  - MCP 官方协议规范：[modelcontextprotocol/specification](https://github.com/modelcontextprotocol/specification)
  - 上千个精选开源 Agent Skills 集合：[VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills)
  - 本手册 5 分钟手写第一个 Skill 教程：[第 06 章 · Skills 与 MCP 实战宝库](../03-精选开源Skills清单/README.md)

### 2. 社区 Skills 爆炸后，“Skill 层安全扫描与破甲加固”成新热点
- **一句话看懂**：随着大家疯狂装第三方开源 Skills 和 MCP 插件，GitHub 和安全圈涌现出大量聚焦 **Skill 层审计、污点扫描与提示词防线** 的轻量化开源工具，专门解决“常规补丁只改 `node_modules` 宿主层、却动不到 Skill 层几十行死板约束”的盲区。
- **直达链接**：
  - 学生党 & 红队向 DSH 破甲与 Skill 层零依赖加固工具：[0xTaoZ/dsh-aegis](https://github.com/0xTaoZ/dsh-aegis)
  - 详细原理与合规实战指南：[第 07 章 · 安全研究与 DSH 破甲加固专题](../02-AI编程与Agent实战/04-安全研究与DSH破甲加固实战.md)

### 3. 本地优先（Local-First）检索正在取代“无脑塞满上下文”
- **一句话看懂**：GitHub Trending 近期涌现多款本地代码库索引与记忆检索工具，核心思路高度一致——**别再把几万行旧聊天和无关代码一股脑塞给大模型**，先在本地毫秒级索引召回相关片段，既省 Token 又提准。
- **直达链接**：
  - 跨会话 Raw-RAG 双层记忆框架（`<1 ms` 召回、100 轮长对话实测省约 80.9% Token）：[0xTaoZ/brain-recall](https://github.com/0xTaoZ/brain-recall)

### 4. 从“单窗口聊天写代码”转向“多 Agent 并行协作与自动接力”
- **一句话看懂**：海外高阶开源玩家已经不再守着单个对话框等一个模型从头写到尾，而是让不同模型分工（架构 / 编码 / 交叉 Review），并在某家模型触发限额时无缝切到下一家继续跑。
- **直达链接**：
  - 本地多 Agent 群聊工作台（macOS，直接复用本地订阅、不碰 API Key、限额自动换家）：[0xTaoZ/onebrain-rooms](https://github.com/0xTaoZ/onebrain-rooms)

### 5. 飞书官方开源 AI 原生命令行 `lark-cli` 与 `lark-openapi-mcp`
- **一句话看懂**：飞书官方推出面向人类与 AI Agent 的命令行与 MCP 套件，内置 200+ 命令与 20+ Agent Skills，直接把云文档、知识库、多维表格和群自动化无缝接入 Claude Code / Codex。
- **直达链接**：
  - 飞书官方 CLI：[larksuite/cli](https://github.com/larksuite/cli)
  - 飞书官方 OpenAPI MCP：[larksuite/lark-openapi-mcp](https://github.com/larksuite/lark-openapi-mcp)

### 6. 从 0 到 1 搞懂 Agent Harness 工程的必看开源教程
- **一句话看懂**：想真正看懂 Claude Code 这类 CLI Agent 底层是怎么通过“大模型 + 工具调用循环”把代码跑起来的，海外和中文社区最火的两本开源硬核教程非常值得刷一遍。
- **直达链接**：
  - 从 0 到 1 手写轻量 Agent Harness：[shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code)
  - Datawhale 系统中文智能体教程：[datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents)

---

> 💡 **欢迎投稿**：如果你在海外社区或 GitHub 刷到特别好用的免费开源 AI 工具 / Skill，欢迎直接在本仓库提 Issue 或 PR 投稿，署你自己的名字收录进下一期速报！
