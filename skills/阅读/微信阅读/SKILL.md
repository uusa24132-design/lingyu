---
name: weixin-reader
description: 抓取微信公众号文章，自动转为 Markdown 格式并下载图片保存到本地。当用户给出微信文章链接、需要抓取/采集/阅读公众号文章时，应使用此 skill。
---

# 微信公众号文章抓取 Skill

抓取微信公众号文章内容，自动转为 Markdown 格式，下载图片，保存到 `D:\自媒体IP\公众号文章\` 目录。

## 技术流程

```
微信文章URL → Playwright浏览器模拟 → HTML解析 → Markdown转换 + 图片下载 → 保存到本地
```

## 能力范围

- ✅ 抓取任意微信公众号文章（通过浏览器模拟绕过反爬虫）
- ✅ 智能转为 Markdown（保留标题、加粗、列表、链接等格式）
- ✅ 自动下载文章中的图片到本地
- ✅ 裸 URL 自动转为可点击链接
- ✅ CSS 样式标题智能识别（微信不使用 `<h2>` 等语义标签）
- ⚠️ 视频无法下载（微信视频是腾讯视频嵌入），但会保留视频链接
- ❌ 不支持登录后才能看的文章

## 依赖

- Python 3.12（路径：`C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe`）
- Playwright Chromium 浏览器引擎
- Python 包：fastmcp, playwright, beautifulsoup4, lxml, aiohttp

## 输出目录

所有文章保存到 `D:\自媒体IP\公众号文章\`，目录结构如下：

```
D:\自媒体IP\公众号文章\
  └── {日期}_{标题}\
      ├── article.md          ← 完整的 Markdown 文章
      └── images\             ← 文章中的图片
          ├── 001.jpg
          └── 002.png
```

## MCP 使用方式

此 skill 已配置为 MCP 服务 `weixin-reader`，AI 可以直接调用 `read_weixin_article` 工具：

```
read_weixin_article(url="https://mp.weixin.qq.com/s/xxx", save=True)
```

参数：
- `url`：微信文章链接（必须以 `https://mp.weixin.qq.com/` 开头）
- `save`：是否保存到本地（默认 True）

## 手动执行方式

如果 MCP 服务不可用，可直接运行 Python 脚本：

```powershell
& "C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe" -c "
import asyncio, sys
sys.path.insert(0, r'D:\自媒体IP\wexin-read-mcp\src')
from scraper import WeixinScraper
async def main():
    s = WeixinScraper()
    r = await s.fetch_article('你的文章URL', save_to_file=True)
    print(f'保存到: {r.get(\"saved_path\",\"\")}')
    await s.cleanup()
asyncio.run(main())
"
```

## 注意事项

- ⚠️ 仅用于个人学习和研究
- ⚠️ 遵守微信公众平台服务协议
- ⚠️ 不建议高频爬取（建议间隔 > 2秒）
