---
name: 会议分享
description: 使用 MCP 组合工作流（Granola + ChatPRD + v0）从需求/会议到 UI 原型的一站式生成，用 GitHub CLI 存档、Cloudflare CLI 部署
---

# 会议分享 Skill

## ⚠️ 强制规则
> [!CAUTION]
> **不允许跳过任何工具调用。** 每个步骤中列出的 MCP/CLI 工具必须全部执行。
> 如果某个工具报错，必须执行对应的 fallback 方案，**绝不允许直接跳过整个步骤**。

> [!CAUTION]
> **绝对不要使用 browser subagent 预览页面，也不要启动 dev server 让用户看 localhost。**
> 构建成功后直接执行 GitHub 存档 + Cloudflare 部署，最终返回两个链接：
> 1. **GitHub 仓库地址**
> 2. **Cloudflare 部署 URL**

## 概述
将会议内容、文章、需求描述，自动转化为精美的交互式网页，并一键部署上线。

## 核心能力
- **多源输入**：支持 Granola 会议记录、微信公众号文章、本地 Markdown、口述需求
- **设计文档**：优先使用 ChatPRD MCP 生成设计规格，不可用时 AI 自动 fallback
- **UI 原型**：通过 v0 MCP 生成 Next.js + Tailwind CSS + shadcn/ui 组件
- **网站图标**：3 种 favicon 方案（自定义渐变 SVG / 开源图标库 iconify / AI 生成），含配色速查表和 layout.tsx 完整 metadata 注册
- **自动部署**：GitHub CLI 存档 + Cloudflare Pages 一键部署
- **最终产出**：GitHub 仓库地址 + Cloudflare Pages 在线 URL

## 工具链及路径

| 工具 | 路径 | 用途 | 必需 |
|------|------|------|------|
| v0 MCP | MCP 服务 | UI 原型生成 | ✅ 必需 |
| ChatPRD MCP | MCP 服务 | 设计文档 | 推荐（有 fallback） |
| Granola MCP | MCP 服务 | 会议记录提取 | 可选 |
| weixin-reader MCP | MCP 服务 | 公众号文章抓取 | 可选 |
| Node.js / npm / npx | `D:\Program Files\nodejs\npm.cmd` | 项目构建 | ✅ 必需 |
| gh CLI | `D:\Program Files\bin\gh.exe` | GitHub 存档 | ✅ 必需 |
| git | `C:\Program Files\Git\cmd\git.exe` | 版本控制 | ✅ 必需 |
| wrangler CLI | `C:\Users\Lenovo\AppData\Roaming\npm\wrangler.cmd` | Cloudflare 部署 | ✅ 必需 |

## 使用方式
运行 workflow：`/会议分享`

## 已知问题与修复
- v0 生成的代码可能有 TypeScript 空值安全问题 → 用局部变量收窄
- PowerShell 的 exit code 1 不一定是真错误 → 检查实际输出
- `page.tsx` 可能引用旧组件 → 生成后必须验证
- Antigravity 进程 PATH 不完整 → 必须使用完整绝对路径调用 CLI
- **绝对不要用 browser subagent 预览** → 构建后直接 GitHub + Cloudflare 部署，返回两个正式链接
- **favicon 注册**：仅写 `icon: "/favicon.svg"` 不够完整，必须同时设置 `shortcut` 和 `apple` 字段

