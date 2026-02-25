# 🧠 Lingyu — AI 自媒体内容创作工具箱

> 17 个 AI Skills + 7 个 Workflows，覆盖从选题、文案、视频到部署的完整内容创作流水线。
> 适用于 [Antigravity](https://antigravity.dev) / Claude Code 等 AI Agent 编码环境。

---

## ✨ 特性

- 🎯 **全流程覆盖**：从热点追踪、文案写作到视频剪辑、网站部署
- 🔌 **MCP 集成**：支持 ChatPRD、v0、Granola、微信阅读等 MCP 服务
- 🔄 **工作流驱动**：每个 workflow 串联多个 skill，实现一键自动化
- 📦 **开箱即用**：直接放入 `.agent/skills/` 目录即可使用

---

## 📂 目录结构

```
lingyu/
├── skills/
│   ├── 可视化/                    # 图表与可视化
│   │   ├── Excalidraw图表/        # Excalidraw 手绘风格图表生成
│   │   ├── Mermaid可视化/         # Mermaid 语法图表（流程图/时序图等）
│   │   └── Obsidian画布/          # Obsidian Canvas 画布生成
│   │
│   ├── 推文/                      # X (Twitter) 内容处理
│   │   ├── X推文归档-baoyu/       # 推文转 Markdown（含媒体下载）
│   │   ├── X推文抓取-fetcher/     # Python 推文抓取工具
│   │   └── X推文转Obsidian/       # 推文导入 Obsidian 知识库
│   │
│   ├── 视频/                      # 视频处理与生产
│   │   ├── YouTube剪辑/           # YouTube 视频下载+字幕+摘要
│   │   ├── 视频剪辑/              # 口播视频自动剪辑（去语气词/静音段）
│   │   └── 视频转录/              # 批量视频转文字
│   │
│   ├── 文案/                      # 文案创作与优化
│   │   ├── 写文案/                # 智能匹配文风的视频文案生成
│   │   ├── 学习文风/              # 分析学习他人文风并沉淀为指南
│   │   ├── 标题标签/              # 多平台标题/话题标签/封面建议
│   │   └── 热点选题/              # 多平台实时热点追踪与选题推荐
│   │
│   ├── 部署/                      # 网页生成与部署
│   │   └── 会议分享/              # 会议/需求→网页，GitHub+Cloudflare一键部署
│   │
│   ├── 阅读/                      # 内容阅读与提取
│   │   ├── 微信阅读/              # 微信公众号文章抓取转 Markdown
│   │   └── notebooklm/            # Google NotebookLM 知识管理
│   │
│   └── 工具/                      # 开发工具
│       └── 技能创建器/            # 快速创建新 skill 的脚手架
│
└── workflows/                     # 工作流（串联多个 skills）
    ├── 写文案.md                  # 从选题到定稿的完整文案流程
    ├── 优化标题.md                # 多平台标题/标签/封面优化
    ├── 学习文风.md                # 分析视频/文案文风
    ├── 追热点.md                  # 多平台热点追踪+选题推荐
    ├── 会议分享.md                # MCP 组合流：需求→设计→原型→部署
    ├── 读微信文章.md              # 微信文章→Markdown
    └── 转录.md                    # 批量视频转文字
```

---

## 🚀 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/YOUR_USERNAME/lingyu.git
```

### 2. 安装 Skills

将 `skills/` 下的目录复制或 symlink 到你的项目 `.agent/skills/` 目录：

```powershell
# Windows（使用 cmd mklink 创建 symlink）
cmd /c 'mklink /D ".agent\skills\写文案" "path\to\lingyu\skills\文案\写文案"'
```

### 3. 安装 Workflows

将 `workflows/` 下的 `.md` 文件复制或 symlink 到 `.agent/workflows/`：

```powershell
cmd /c 'mklink ".agent\workflows\写文案.md" "path\to\lingyu\workflows\写文案.md"'
```

### 4. 使用

在 AI Agent 对话中直接调用 workflow：

```
/写文案
/追热点
/会议分享
/优化标题
```

---

## 📋 Skills 一览

| 分类 | Skill | 描述 |
|------|-------|------|
| 🎨 可视化 | Excalidraw图表 | 生成 Excalidraw 手绘风格图表 |
| 🎨 可视化 | Mermaid可视化 | 生成 Mermaid 语法图表 |
| 🎨 可视化 | Obsidian画布 | 生成 Obsidian Canvas 画布 |
| 🐦 推文 | X推文归档-baoyu | 推文/帖子转 Markdown，支持媒体下载 |
| 🐦 推文 | X推文抓取-fetcher | Python 推文内容抓取 |
| 🐦 推文 | X推文转Obsidian | 推文内容导入 Obsidian |
| 🎬 视频 | YouTube剪辑 | YouTube 视频下载、字幕提取、摘要生成 |
| 🎬 视频 | 视频剪辑 | 口播视频自动剪辑（去语气词/静音/重复） |
| 🎬 视频 | 视频转录 | 批量视频转文字 |
| ✍️ 文案 | 写文案 | 智能匹配文风，完整视频文案生成 |
| ✍️ 文案 | 学习文风 | 分析他人文风，沉淀为可复用指南 |
| ✍️ 文案 | 标题标签 | 基于平台算法优化标题/话题标签/封面 |
| ✍️ 文案 | 热点选题 | 多平台实时热点追踪与选题智能推荐 |
| 🚀 部署 | 会议分享 | 会议/需求→交互网页，一键 GitHub+Cloudflare 部署 |
| 📖 阅读 | 微信阅读 | 微信公众号文章抓取并转 Markdown |
| 📖 阅读 | notebooklm | Google NotebookLM 知识管理集成 |
| 🔧 工具 | 技能创建器 | 快速创建新 skill 的脚手架工具 |

---

## 🔄 Workflows 一览

| Workflow | 描述 | 涉及 Skills |
|----------|------|------------|
| `/写文案` | 从选题到定稿的完整文案流程 | 写文案、学习文风、热点选题 |
| `/优化标题` | 多平台标题、标签、封面优化 | 标题标签 |
| `/学习文风` | 分析视频/文案的文风特征 | 学习文风 |
| `/追热点` | 多平台热点追踪+智能选题推荐 | 热点选题 |
| `/会议分享` | MCP 组合流：需求→设计→原型→部署 | 会议分享 |
| `/读微信文章` | 微信公众号文章→本地 Markdown | 微信阅读 |
| `/转录` | 批量转录视频为文字 | 视频转录 |

---

## 🛠️ 依赖 & 前置条件

| 工具 | 用途 | 安装 |
|------|------|------|
| Node.js / npm | 脚本运行 | [nodejs.org](https://nodejs.org) |
| Python 3.x | 部分脚本 | [python.org](https://python.org) |
| ffmpeg | 视频处理 | [ffmpeg.org](https://ffmpeg.org) |
| yt-dlp | YouTube 下载 | `pip install yt-dlp` |
| gh CLI | GitHub 操作 | [cli.github.com](https://cli.github.com) |
| wrangler | Cloudflare 部署 | `npm install -g wrangler` |

**MCP 服务（可选）**：
- [ChatPRD](https://chatprd.ai) — 设计文档生成
- [v0](https://v0.dev) — UI 原型生成
- Granola — 会议记录
- 微信阅读 MCP — 公众号文章抓取

---

## 📄 License

[MIT](LICENSE)

---

## 🤝 贡献

欢迎 PR 和 Issue！如果你有好用的 AI 内容创作技能，欢迎提交。

---

> 🧠 **Lingyu**（灵羽）— 让 AI 成为你的内容创作羽翼
