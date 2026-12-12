<div align="center">

# Open AI Playbook · 开源 AI 与 Agent 实战手册

**Agent = AI 大脑（Model） + 运行框架（Harness） + 技能（Skills） + 长期记忆（Memory）**

不卖课 · 不商业化 · 100% 开源免费的中文 AI 与 Agent 实战指南

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/0xTaoZ/open-ai-playbook?style=social)](https://github.com/0xTaoZ/open-ai-playbook)
[![Follow @0xTaoZ](https://img.shields.io/github/followers/0xTaoZ?label=Follow%200xTaoZ&style=social)](https://github.com/0xTaoZ)

[开始阅读（零基础）](./01-零基础入门/00-什么是Agent、Harness与破甲（大白话版）.md) · [AI 编程与 Agent 实战](./02-AI编程与Agent实战/01-主流AI编程工具对比.md) · [精选开源 Skills 宝库](./03-精选开源Skills清单/README.md) · [每日海外开源速报](./04-每日海外开源速报/README.md)

</div>

---

## 🎯 为什么要写这本手册？

刷了一圈中文 AI 内容，满屏不是卖课就是贩卖焦虑。真正每天拿 AI 写代码、跑 Agent、做办公提效的人，反而缺一份**说人话、直接能抄、全部开源免费**的实战手册。

本仓库由开源 Agent 开发者 [@0xTaoZ](https://github.com/0xTaoZ) 发起并与社区伙伴持续共建，涵盖从**零基础概念与办公 PPT**，到 **Claude Code / Codex / DeepSeek Harness 实战、省 80% Token 记忆架构、多 Agent 协作与 DSH 破甲加固**的完整路线。

> ⭐ **所有免费开源工具包、更新日志与 Skills 源码均持续发布在 GitHub**：如果这本手册帮到了你，欢迎点个 **Star** 并 **Follow [@0xTaoZ](https://github.com/0xTaoZ)**，发新工具和新 Skill 第一时间收到通知！

---

## 🗺️ 学习路线图（按你的身份选一条直接进）

```mermaid
flowchart LR
    Start["🚀 00 搞懂 Agent、Harness 与破甲"] --> A["📊 零基础办公党"]
    Start --> B["💻 AI 编程与 Agent 开发者"]
    Start --> C["🛡️ 学生党 / 红队与安全研究"]

    A --> A1["01 主流大模型怎么选"]
    A1 --> A2["02 10 分钟做 PPT 与办公模板"]
    A2 --> S["🧩 06 精选开源 Skills 清单"]

    B --> B1["03 CC / Codex / Trae 对比"]
    B1 --> B2["04 省 80% Token（brain-recall）"]
    B2 --> B3["05 多 Agent 自动接力（OneBrain）"]
    B3 --> S

    C --> C1["dsh-aegis（DSH 破甲与 Skill 层加固）"]
    C1 --> S
```

---

## 📖 完整目录导航

### 第一部分：零基础大白话入门
| 章节 | 内容简介 | 适合谁 |
| --- | --- | --- |
| [00 · 什么是 Agent、Harness 与破甲？](./01-零基础入门/00-什么是Agent、Harness与破甲（大白话版）.md) | 3 分钟听懂 Agent = 大脑 + Harness 手脚 + Skills + 记忆，以及 DSH 破甲与开源三件套 | 所有人必读 |
| [01 · 主流大模型怎么选](./01-零基础入门/01-主流大模型怎么选.md) | DeepSeek / Claude / GPT / Gemini / 豆包 一张表按场景选型 | 零基础新手 |
| [02 · 办公与 PPT 实战玩法](./01-零基础入门/02-办公与PPT实战玩法.md) | 10 分钟做 PPT、3 分钟读 50 页 PDF、写周报的可直接复制模板 | 办公党 / 学生党 |

### 第二部分：AI 编程与 Harness 实战
| 章节 | 内容简介 | 适合谁 |
| --- | --- | --- |
| [03 · 主流 AI 编程工具对比](./02-AI编程与Agent实战/01-主流AI编程工具对比.md) | Claude Code（CC）、Codex、Cursor、Trae、DeepSeek、WorkBuddy 实测对比 | 编程入门 / 开发者 |
| [04 · 上下文工程与省 Token 实战](./02-AI编程与Agent实战/02-上下文与省Token实战.md) | 彻底解决 AI 换窗口失忆与 Token 消耗过快（配套开源项目 `brain-recall`） | 重度 AI 开发者 |
| [05 · 多 Agent 协作与额度自动接力](./02-AI编程与Agent实战/03-多Agent协作与自动接力.md) | 解决单模型限额卡死，把多家 CLI 拉进一个群协同干活（配套 `OneBrain Rooms`） | 多模型重度用户 |

### 第三部分：Skills 宝库与每日一手情报
| 模块 | 内容简介 | 更新频率 |
| --- | --- | --- |
| [06 · 中文精选开源 Skills 清单](./03-精选开源Skills清单/README.md) | 按办公 / 编程 / 创作分类的精选 `SKILL.md` 清单与一键安装教程 | 持续更新 |
| [07 · 每日海外开源 AI 速报](./04-每日海外开源速报/README.md) | 多 Agent 工作流每日追踪整理的海外最新开源项目与实战玩法 | 每日更新 |

---

## 🚀 配套开源三件套（全部免费开源，直接可用）

学完教程想立刻用上实战工具？下面 3 个开源项目全部代码公开，欢迎下载体验、提 Issue 和点 Star：

| 项目 | 一句话核心能力 | 适用场景 | 链接 |
| --- | --- | --- | --- |
| **OneBrain Rooms** | 本地多 Agent 群聊工作台（macOS），直接复用本地已有订阅、不碰 API Key，一家额度用完自动换家接着干 | Claude Code / Codex / Gemini / DeepSeek 协同开发 | [0xTaoZ/onebrain-rooms](https://github.com/0xTaoZ/onebrain-rooms) |
| **brain-recall** | 双层 Raw-RAG 跨会话共享记忆检索层，毫秒级召回历史工作记录，100 轮长对话实测省约 **80.9% Token** | 解决 AI 换窗口失忆、节省高昂上下文 Token | [0xTaoZ/brain-recall](https://github.com/0xTaoZ/brain-recall) |
| **dsh-aegis** | 零依赖 DSH 破甲与 Skill 层扫描加固工具，专门针对 **学生党** 与 **红队 / 安全研究** 深度优化 | DeepSeek / DSH 学习实验、CTF 与授权红队演练 | [0xTaoZ/dsh-aegis](https://github.com/0xTaoZ/dsh-aegis) |

---

## 🤝 参与共建（欢迎提 PR / Issue）

不管你是刚入门想分享一条好用的做 PPT 提示词，还是资深开发者想推荐一个宝藏 `SKILL.md` 或纠错，都非常欢迎！详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

- 只收录**真实可用、开源免费**的内容；
- 严禁夹带卖课链接、付费引流二维码或推广广告；
- 每位有效贡献者均会保留完整 Git 贡献记录并署名致谢。

---

## 📈 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=0xTaoZ/open-ai-playbook&type=Date)](https://star-history.com/#0xTaoZ/open-ai-playbook&Date)

---

## 📜 开源协议

本项目基于 [MIT License](./LICENSE) 开源，欢迎自由学习、分享与二次共建。
