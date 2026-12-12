<div align="center">

# Open AI Playbook · 开源 AI 与 Agent 实战手册

**Agent = AI 大脑（Model） + 运行框架（Harness） + 技能（Skills） + 长期记忆（Memory）**

不卖课 · 不商业化 · 100% 开源免费的中文 AI 与 Agent 体系化实战指南

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Follow @0xTaoZ](https://img.shields.io/github/followers/0xTaoZ?label=Follow%200xTaoZ&style=social)](https://github.com/0xTaoZ)

[00 全景概念](./01-零基础入门/00-什么是Agent、Harness与破甲（大白话版）.md) · [零基础办公/PPT](./01-零基础入门/02-办公与PPT实战玩法.md) · [Vibe Coding 与编程工具](./02-AI编程与Agent实战/01-主流AI编程工具对比.md) · [Skills 与 MCP 实战](./03-精选开源Skills清单/README.md) · [每日开源速报](./04-每日海外开源速报/README.md)

</div>

---

## 🎯 这本手册解决什么问题？

很多人想学 AI，但网上的资料要么是零散的营销号焦虑贴，要么是动辄几千块的付费课，要么全是英文文档门槛太高。

本手册由开源 Agent 开发者 [@0xTaoZ](https://github.com/0xTaoZ) 维护，目标是做一份**从零基础到硬核工程落地都能直接照着做**的中文开源教程——不仅讲清 **LLM、Prompt、RAG、MCP、Skills、Harness、Agent、破甲** 这些核心概念，还提供可直接复制的模板、命令行实操步骤、真实避坑经验，以及配套开源工具。

> ⭐ **欢迎点个 Star 并 Follow [@0xTaoZ](https://github.com/0xTaoZ)**：所有免费开源工具包、更新日志、精选 Skills 源码和每日海外开源速报都会持续更新在 GitHub。

---

## 🗺️ 学习路线图（按你的目标选一条开始）

```mermaid
flowchart LR
    Start["🚀 00 搞懂 LLM / RAG / MCP / Skill / Harness / Agent"] --> A["📊 零基础办公提效"]
    Start --> B["💻 Vibe Coding 与 AI 编程"]
    Start --> C["🛡️ 学生党 / 红队与安全研究"]

    A --> A1["01 主流大模型选型与免费方案"]
    A1 --> A2["02 Prompt 心法与 PPT / PDF / 周报模板"]
    A2 --> S["🧩 06 Skills 与 MCP 实战宝库"]

    B --> B1["03 Vibe Coding 与主流编程工具深度对比"]
    B1 --> B2["04 上下文工程与省 80% Token（brain-recall）"]
    B2 --> B3["05 多 Agent 协作与断额接力（OneBrain）"]
    B3 --> S

    C --> C1["07 DSH 破甲与 Skill 层加固（dsh-aegis）"]
    C1 --> S
```

---

## 📖 完整课程与章节目录

### 第一部分：零基础全景入门（不写代码也能立刻提效）
| 章节 | 你将学会什么 | 适合谁 |
| --- | --- | --- |
| [00 · 全景概念大白话](./01-零基础入门/00-什么是Agent、Harness与破甲（大白话版）.md) | 彻底搞懂 LLM、Prompt、RAG、MCP、Skills、Harness、Agent、破甲分别是什么、怎么配合 | 所有人必读 |
| [01 · 主流大模型怎么选 & 免费方案](./01-零基础入门/01-主流大模型怎么选.md) | DeepSeek / Kimi / 豆包 / Claude / GPT / Gemini 能力对比、国内直连免费方案与选型策略 | 零基础新手 |
| [02 · Prompt 心法与办公 / PPT 实战](./01-零基础入门/02-办公与PPT实战玩法.md) | 4 步通用 Prompt 公式 + 6 套直接可抄的 PPT、50 页 PDF、Excel、周报、润色、自学模板 | 办公党 / 学生党 |

### 第二部分：Vibe Coding、AI 编程与多 Agent 工程
| 章节 | 你将学会什么 | 适合谁 |
| --- | --- | --- |
| [03 · Vibe Coding 与主流 AI 编程工具指南](./02-AI编程与Agent实战/01-主流AI编程工具对比.md) | 零基础 15 分钟做第一个网页/小工具 + Claude Code / Codex / Cursor / Trae / DeepSeek / WorkBuddy 实战配置 | 编程新手 / 开发者 |
| [04 · 上下文工程与省 Token 实战](./02-AI编程与Agent实战/02-上下文与省Token实战.md) | 解决 AI 失忆与烧额度问题：三层上下文管理法 + 开源记忆框架 `brain-recall` 安装实操 | 重度 AI 开发者 |
| [05 · 多 Agent 协作与额度自动接力](./02-AI编程与Agent实战/03-多Agent协作与自动接力.md) | 单模型限额卡死怎么破、多模型交叉 Review 分工模式 + `OneBrain Rooms` 实战配置 | 多模型重度用户 |

### 第三部分：Skills 生态、MCP、安全专题与每日速报
| 章节 | 你将学会什么 | 适合谁 |
| --- | --- | --- |
| [06 · Skills（`SKILL.md`）与 MCP 实战宝库](./03-精选开源Skills清单/README.md) | 5 分钟手把手写出你的第一个 `SKILL.md` + 搞懂 MCP 协议 + 分类精选开源 Skills 安装清单 | 全员进阶 |
| [07 · 安全研究、CTF 与 DSH 破甲加固专题](./02-AI编程与Agent实战/04-安全研究与DSH破甲加固实战.md) | 为什么常规补丁只到 `node_modules` 却挡不住 Skill 层拦截 + `dsh-aegis` 实操与合规边界 | 学生党 / 红队研究 |
| [08 · 每日海外开源 AI 速报](./04-每日海外开源速报/README.md) | 多 Agent 工作流每日追踪整理的海外最新开源项目、工具更新与实用玩法 | 每日跟进前沿 |

---

## 🚀 配套开源三件套（全部免费开源，直接可用）

学完教程想立刻用上实战工具？下面 3 个核心开源项目全部代码公开、零商业套路，欢迎按需自取，觉得顺手记得点个 **Star** 支持持续维护：

### 1. 🧩 [OneBrain Rooms](https://github.com/0xTaoZ/onebrain-rooms) — 本地多 Agent 群聊工作台（macOS）
- **解决痛点**：开一堆终端来回复制粘贴、写到一半某家 AI 撞限额卡死。
- **核心亮点**：直接复用你本机已有的 Claude Code / Codex / Gemini CLI / DeepSeek 订阅（**不碰 API Key**），拉进同一个群里 `@` 谁谁干活，一家额度用完**自动换家无缝接力**，支持一键下载 DMG 开箱即用。

### 2. 🧠 [brain-recall](https://github.com/0xTaoZ/brain-recall) — 跨会话共享记忆与省 Token 引擎
- **解决痛点**：换个窗口/换个工具 AI 就彻底失忆，长对话 Token 像流水一样烧。
- **核心亮点**：本地优先的 **Raw-RAG 双层记忆框架**（CLI + MCP Server，零额外 LLM 调用费），入库自动脱敏防密钥泄露，`<1 ms` 召回历史工作记录，**100 轮长对话实测省约 80.9% Token**，兼容 Claude Code / Codex / Gemini CLI / Cursor / OpenCode。

### 3. 🛡️ [dsh-aegis](https://github.com/0xTaoZ/dsh-aegis) — 学生党 & 红队向 DSH 破甲与 Skill 层加固工具
- **解决痛点**：常规补丁只停留在 `node_modules` 宿主层，拦不住 Skill 层里几十行死板约束导致的误杀拒答。
- **核心亮点**：专门面向 **学生党** 与 **红队 / 安全研究（学习实验、CTF、授权演练）** 深度优化，直达 Skill 层执行 **Scan → Detect → Seal**，**零外部依赖**，源码完全透明可审计。

---

## 🤝 参与共建

不管你是刚入门想补充一条好用的办公提示词，还是资深开发者想推荐宝藏 `SKILL.md`、补充国产工具实测或纠错，都非常欢迎提 PR / Issue！详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

---

## 📜 开源协议

本项目基于 [MIT License](./LICENSE) 开源，欢迎自由学习、分享与二次共建。
