---
name: video-transcribe
description: 批量转录视频目录中的所有 mp4 文件为 Markdown 格式文字。当用户需要将视频转为文字、提取视频内容、或批量转录视频时，应使用此 skill。
---

# 视频批量转录 Skill

将 `D:\自媒体IP\视频\` 目录下的所有 mp4 文件转录为文字，自动格式化为 Markdown，结果保存到 `D:\自媒体IP\转录文本\`。

## 技术流程

```
视频(mp4) → 提取音频(ffmpeg) → ASR转录(qwen3-asr-flash) → Markdown格式化(qwen-plus) → 保存(.md)
```

## 依赖

- Python 3.12（路径：`C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe`）
- ffmpeg（需在 PATH 中）
- dashscope Python 包
- 火山引擎 / 阿里云 API Key（已配置在环境变量中）

## 执行步骤

### 第一步：运行转录脚本

刷新 PATH 环境变量并执行 `scripts/transcribe_videos.py`：

```powershell
$env:Path = [System.Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path", "User"); & "C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe" "<skill_directory>/scripts/transcribe_videos.py"
```

> 注意：`<skill_directory>` 替换为此 skill 的实际安装路径。

### 第二步：检查转录结果

列出转录完成的文件：

```powershell
Get-ChildItem "D:\自媒体IP\转录文本" -Filter "*.md" | Sort-Object Name | Format-Table Name, @{N="Size(KB)";E={[math]::Round($_.Length/1KB,1)}}, LastWriteTime -AutoSize
```

### 第三步：汇报结果

向用户报告转录完成情况：
- 成功和失败的文件数量
- 转录文本目录路径
- 如有失败，说明失败原因
