# 中文精选开源 Skills 清单

> 什么是 **Skill（`SKILL.md`）**？  
> 你可以把它理解成给 AI 装的「专业技能插件」：一个文件夹里写清楚某种任务的标准流程、避坑规则和辅助脚本，AI 读完就能立刻按专家级标准帮你干活，而且跨 Claude Code、Codex、Cursor 等主流工具通用。

本清单持续收集**实测好用、开源免费**的 Skills，欢迎社区朋友通过 PR 或群聊推荐补充！

---

## 一、快速安装方法（通用）

大部分 `SKILL.md` 只需要把对应文件夹放进你工具的 Skills 目录即可自动生效：
- Claude Code：`~/.claude/skills/<skill-name>/SKILL.md`
- 通用 Agent / 多工具共享目录：`~/.agents/skills/<skill-name>/SKILL.md`

---

## 二、按场景分类精选（首批收录）

### 1. 办公、文档与效率（零基础也能直接用）
| Skill / 项目 | 解决什么问题 | 仓库地址 |
| --- | --- | --- |
| **PPT / PDF / 文档处理 Skills** | 按结构化规范读取、拆解与生成 PDF/文档，避免大文件直接撑爆上下文 | 社区持续整理中 |
| **飞书官方 CLI & Skills（`lark-cli`）** | 官方出品，自带 200+ 命令与 20+ Agent Skills，直接操作飞书文档、知识库、多维表格与群聊 | [larksuite/cli](https://github.com/larksuite/cli) |

### 2. 编程、代码审查与工程工作流
| Skill / 项目 | 解决什么问题 | 仓库地址 |
| --- | --- | --- |
| **Awesome Agent Skills 合集** | 收录上千个开源 Agent Skills，覆盖前端、后端、测试、架构与部署 | [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) |
| **Hello Agents 系统教程** | 从零理解并动手构建智能体框架与上下文/记忆机制 | [datawhalechina/hello-agents](https://github.com/datawhalechina/hello-agents) |
| **brain-recall 跨会话记忆** | 双层 Raw-RAG 记忆检索，解决换窗口失忆并大幅节省 Token | [0xTaoZ/brain-recall](https://github.com/0xTaoZ/brain-recall) |

### 3. 内容创作与图文卡片
| Skill / 项目 | 解决什么问题 | 仓库地址 |
| --- | --- | --- |
| **归藏社交卡片 Skill** | 将长文章与笔记一键排版渲染成 3:4 竖版社媒图文卡片 | [op7418/guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill) |
| **小红书图文插画 Skill** | 多种 3:4 风格模板与无头浏览器自动出图工作流 | [huangxinping/xiaohongshu-illustration-skill](https://github.com/huangxinping/xiaohongshu-illustration-skill) |
| **Media Creator Skills** | 面向短视频脚本、标题钩子与多平台文案拆解的创作 Skill 集合 | [WebJeffery/media-creator-skills](https://github.com/WebJeffery/media-creator-skills) |

---

## 三、推荐你私藏的好用 Skill

如果你用过某个真正提效的免费开源 Skill（或者自己写了一个想分享给大家），欢迎直接提 Issue / PR，或者在社区群里发出来，我们会署上你的名字收录进本清单。
