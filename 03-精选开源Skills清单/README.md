# 06 · Agent Skills（`SKILL.md`）与 MCP 实战宝库

> 如果说大模型是“发动机”，**Skills** 和 **MCP** 就是让你真正甩开普通聊天框、把 AI 变成专属工作流的两大核心武器。

---

## 一、5 分钟手把手写出你的第一个 `SKILL.md`

任何你每周重复做 3 次以上的任务（写周报、做 PPT 大纲、代码审查、整理会议纪要、社媒出图），都值得写成一个 `SKILL.md`。

### 1. 标准目录结构
```text
my-first-skill/
├── SKILL.md          # 核心说明书（必填，AI 读这个文件学会干活）
├── references/       # 可选：示例模板、风格规范
└── scripts/          # 可选：辅助 Python/Shell 脚本
```

### 2. 一份直接可抄的 `SKILL.md` 模板
```markdown
---
name: weekly-report-helper
description: 将零散工作记录整理成 300 字以内、结果导向的中文周报。当用户说“写周报”“整理本周工作”时触发。
---

# 周报整理规范

## 执行步骤
1. 读取用户提供的原始工作记录或 git log；
2. 按「本周完成」「推进中与卡点」「下周计划」三块归类；
3. 每条完成项尽量用「动作 + 可验证结果」表达，不编造数据。

## 红线约束
- 总字数控制在 300 字以内；
- 禁止使用“赋能”“抓手”“闭环”等空洞套话。
```

### 3. 放到哪里自动生效？
把文件夹放进对应目录即可：
- **Claude Code**：`~/.claude/skills/<skill-name>/SKILL.md`
- **多工具共享目录**：`~/.agents/skills/<skill-name>/SKILL.md`
- **项目级专用 Skill**：`<你的项目根目录>/.agents/skills/<skill-name>/SKILL.md`

---

## 二、MCP（Model Context Protocol）快速理解与常用清单

**一句话理解 MCP**：给 AI 装的标准化“外接工具插槽”。配好一个 MCP Server 后，AI 就能直接读写 GitHub、查数据库、操作浏览器、读写飞书文档，而不用你手动复制粘贴。

常见高频免费开源 MCP 方向：
- **GitHub MCP**：让 AI 直接查仓库、读 Issue、建 PR、看代码提交；
- **飞书官方 MCP / CLI**：[`larksuite/lark-openapi-mcp`](https://github.com/larksuite/lark-openapi-mcp) & [`larksuite/cli`](https://github.com/larksuite/cli)，直接让 Agent 读写飞书云文档、知识库、多维表格与群消息；
- **Playwright / Browser MCP**：让 AI 自主打开网页、截图验证 UI、调试前端页面；
- **Memory / Context MCP**：如 **[`0xTaoZ/brain-recall`](https://github.com/0xTaoZ/brain-recall)**，把跨会话脱敏记忆检索直接暴露成 MCP 工具给 Claude Code / Codex / Cursor 共用。

---

## 三、中文精选开源 Skills 清单（持续更新）

### 1. 办公、文档与效率
| Skill / 项目 | 解决什么问题 | 仓库地址 |
| --- | --- | --- |
| **飞书官方 CLI & Skills（`lark-cli`）** | 官方出品，自带 200+ 命令与 20+ Agent Skills，直接操作飞书文档、知识库、多维表格与群聊 | [larksuite/cli](https://github.com/larksuite/cli) |
| **飞书官方 OpenAPI MCP** | 官方 MCP 服务端，将飞书开放接口标准化接入各类 AI 编程工具 | [larksuite/lark-openapi-mcp](https://github.com/larksuite/lark-openapi-mcp) |

### 2. 编程、记忆、安全与工程工作流
| Skill / 项目 | 解决什么问题 | 仓库地址 |
| --- | --- | --- |
| **Awesome Agent Skills 合集** | 收录上千个开源 Agent Skills，覆盖前后端、测试、架构与部署 | [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) |
| **Learn Claude Code（Harness 实战）** | 从 0 到 1 理解 Agent Harness 工程设计与工具调用循环 | [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) |
| **Hello Agents 系统教程** | 从零系统学习智能体底层原理、框架与 Memory 设计 | [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) |
| **brain-recall 跨会话记忆** | 双层 Raw-RAG 记忆检索，解决换窗口失忆并实测省约 80.9% Token | [0xTaoZ/brain-recall](https://github.com/0xTaoZ/brain-recall) |
| **dsh-aegis（DSH 破甲加固）** | 面向学生党与红队/安全研究的 Skill 层扫描、检测与破甲加固工具（零依赖） | [0xTaoZ/dsh-aegis](https://github.com/0xTaoZ/dsh-aegis) |

### 3. 内容创作与图文排版
| Skill / 项目 | 解决什么问题 | 仓库地址 |
| --- | --- | --- |
| **归藏社交卡片 Skill** | 将长文章与笔记排版渲染为 3:4 竖版社媒图文卡片 | [op7418/guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill) |
| **小红书图文插画 Skill** | 多种 3:4 风格模板与无头浏览器自动出图工作流 | [huangxinping/xiaohongshu-illustration-skill](https://github.com/huangxinping/xiaohongshu-illustration-skill) |
| **Media Creator Skills** | 面向短视频脚本、标题钩子与多平台文案拆解的创作 Skill 集合 | [WebJeffery/media-creator-skills](https://github.com/WebJeffery/media-creator-skills) |

---

## 四、欢迎提交你私藏的好用 Skill
如果你用过某个真正提效的免费开源 Skill（或者自己写了一个想分享给大家），欢迎直接在本仓库提 PR 或 Issue，我们会署上你的名字收录进本清单！
