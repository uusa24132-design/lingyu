# X Fetcher

抓取 X (Twitter) 帖子内容的命令行工具。支持普通推文和 X Article 长文章。

> 来源: [Jane-xiaoer/x-fetcher](https://github.com/Jane-xiaoer/x-fetcher)

## 功能

- 抓取普通推文（文字、图片、视频链接）
- 抓取 X Article 长文章（完整正文，Markdown 格式）
- 获取互动数据（点赞、转发、浏览量、书签数）

## 使用

```bash
pip install requests
python fetch_x.py "https://x.com/user/status/xxx" --save-md
```

## 与 baoyu-danger-x-to-markdown 的区别

| 特性 | x-fetcher | baoyu-danger-x-to-markdown |
|------|-----------|---------------------------|
| 语言 | Python | TypeScript (Bun) |
| API | fxtwitter (免登录) | X 私有 API (需 Cookie) |
| 互动数据 | ✅ 点赞/转发/浏览/书签 | ❌ |
| 媒体下载 | ❌ 仅链接 | ✅ 本地下载 |
| Article | ✅ 完整 Markdown | ✅ 完整 Markdown |
| 依赖 | requests | Bun 运行时 |
