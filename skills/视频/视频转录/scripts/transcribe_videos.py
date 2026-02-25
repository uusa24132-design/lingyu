# -*- coding: utf-8 -*-
"""
视频批量转录脚本
使用阿里云 DashScope qwen3-asr-flash 模型将视频中的语音转为文字，
并自动格式化为 Markdown 格式输出。

使用方法:
    1. 安装依赖: pip install dashscope
    2. 确保已安装 ffmpeg 并在 PATH 中
    3. 运行: python transcribe_videos.py

脚本流程:
    视频(mp4) -> 提取音频(mp3) -> ASR转录 -> LLM格式化 -> 保存Markdown(.md)
"""

import os
import sys
import json
import subprocess
import time

# 修复 Windows 控制台编码问题
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import dashscope
from dashscope import Generation

# ==================== 配置区域 ====================
API_KEY = "sk-5c8a9173e36d4f92b9f3a0414aa161ad"
ASR_MODEL = "qwen3-asr-flash"
FORMAT_MODEL = "qwen-plus"  # 用于 Markdown 格式化的文本模型

# 目录配置
BASE_DIR = r"D:\自媒体IP"
VIDEO_DIR = os.path.join(BASE_DIR, "视频")
OUTPUT_DIR = os.path.join(BASE_DIR, "阿凌的转录文本")
TEMP_AUDIO_DIR = os.path.join(BASE_DIR, "临时音频")

# API 配置
dashscope.api_key = API_KEY
dashscope.base_http_api_url = 'https://dashscope.aliyuncs.com/api/v1'
# ==================== 配置结束 ====================

MARKDOWN_PROMPT = """你是一个文本编辑助手。请将下面的语音转录文本整理为格式优美的 Markdown 文档。

要求：
1. 添加一级标题：使用日期作为标题（从文件名提取）
2. 添加二级标题：根据内容概括一个简短的主题
3. 合理分段：根据内容逻辑划分段落，不要把所有内容堆在一个段落
4. 金句高亮：从内容中提取最核心的一句话，用 Markdown 引用加粗格式（> **内容**）放在文末
5. 适当润色标点和语气词，但不要改变原意
6. 不要添加原文中没有的内容

日期标题：{title}

原始转录文本：
{text}

请直接输出 Markdown 内容，不需要用代码块包裹："""


def ensure_dirs():
    """创建输出目录"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(TEMP_AUDIO_DIR, exist_ok=True)


def extract_audio(video_path, audio_path):
    """使用 ffmpeg 从视频中提取音频 (mp3 格式, 16kHz, 单声道)"""
    cmd = [
        "ffmpeg", "-y",
        "-i", video_path,
        "-vn",
        "-acodec", "libmp3lame",
        "-ar", "16000",
        "-ac", "1",
        "-b:a", "64k",
        audio_path
    ]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )
        if result.returncode != 0:
            print(f"  [X] ffmpeg error: {result.stderr[-200:]}")
            return False
        return True
    except FileNotFoundError:
        print("[X] ffmpeg not found! Please install ffmpeg first.")
        print("    Download: https://ffmpeg.org/download.html")
        sys.exit(1)


def transcribe_audio(audio_path):
    """调用阿里云 ASR API 转录音频文件"""
    file_uri = f"file://{audio_path}"

    messages = [
        {"role": "system", "content": [{"text": ""}]},
        {"role": "user", "content": [{"audio": file_uri}]}
    ]

    try:
        response = dashscope.MultiModalConversation.call(
            api_key=API_KEY,
            model=ASR_MODEL,
            messages=messages,
            result_format="message",
            asr_options={
                "language": "zh",
                "enable_itn": True
            }
        )

        if response.status_code == 200:
            output = response.output
            if output and "choices" in output:
                choices = output["choices"]
                if choices and len(choices) > 0:
                    message = choices[0].get("message", {})
                    content = message.get("content", [])
                    if content and len(content) > 0:
                        text = content[0].get("text", "")
                        return text
            return str(response.output)
        else:
            print(f"  [X] ASR error: HTTP {response.status_code}")
            print(f"      Message: {response.message}")
            return None
    except Exception as e:
        print(f"  [X] Transcription error: {e}")
        return None


def format_to_markdown(raw_text, title):
    """调用 LLM 将原始转录文本格式化为 Markdown"""
    prompt = MARKDOWN_PROMPT.format(title=title, text=raw_text)

    try:
        response = Generation.call(
            api_key=API_KEY,
            model=FORMAT_MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
            result_format="message"
        )

        if response.status_code == 200:
            output = response.output
            if output and "choices" in output:
                choices = output["choices"]
                if choices and len(choices) > 0:
                    message = choices[0].get("message", {})
                    content = message.get("content", "")
                    return content
            return None
        else:
            print(f"  [!] Format API error: {response.message}")
            return None
    except Exception as e:
        print(f"  [!] Format error: {e}")
        return None


def get_video_files():
    """获取视频目录下的所有 mp4 文件，按名称排序"""
    if not os.path.exists(VIDEO_DIR):
        print(f"[X] Video directory not found: {VIDEO_DIR}")
        sys.exit(1)

    videos = [f for f in os.listdir(VIDEO_DIR) if f.lower().endswith(".mp4")]
    videos.sort()
    return videos


def main():
    print("=" * 60)
    print("  [Video Batch Transcription Tool]")
    print(f"  ASR Model:    {ASR_MODEL}")
    print(f"  Format Model: {FORMAT_MODEL}")
    print(f"  Output:       Markdown (.md)")
    print("=" * 60)

    ensure_dirs()
    videos = get_video_files()

    if not videos:
        print("[!] No .mp4 video files found!")
        return

    print(f"\n[i] Found {len(videos)} video files:")
    for v in videos:
        size_mb = os.path.getsize(os.path.join(VIDEO_DIR, v)) / (1024 * 1024)
        print(f"    - {v}  ({size_mb:.1f} MB)")

    print(f"\n[>] Starting transcription...\n")

    success_count = 0
    fail_count = 0

    for i, video_name in enumerate(videos, 1):
        video_path = os.path.join(VIDEO_DIR, video_name)
        base_name = os.path.splitext(video_name)[0]
        audio_path = os.path.join(TEMP_AUDIO_DIR, f"{base_name}.mp3")
        output_path = os.path.join(OUTPUT_DIR, f"{base_name}.md")

        print(f"[{i}/{len(videos)}] {video_name}")

        # 检查是否已经转录过
        if os.path.exists(output_path):
            print(f"  [skip] Already exists, skipping")
            success_count += 1
            continue

        # Step 1: 提取音频
        print(f"  [1/3] Extracting audio...")
        if not extract_audio(video_path, audio_path):
            fail_count += 1
            continue

        audio_size = os.path.getsize(audio_path) / (1024 * 1024)
        print(f"  [OK] Audio extracted ({audio_size:.1f} MB)")

        # Step 2: ASR 转录
        print(f"  [2/3] Transcribing...")
        raw_text = transcribe_audio(audio_path)

        if not raw_text:
            print(f"  [X] Transcription failed")
            fail_count += 1
            if os.path.exists(audio_path):
                os.remove(audio_path)
            continue

        preview = raw_text[:60] + "..." if len(raw_text) > 60 else raw_text
        print(f"  [OK] Transcribed: {preview}")

        # Step 3: LLM 格式化为 Markdown
        print(f"  [3/3] Formatting to Markdown...")
        markdown_text = format_to_markdown(raw_text, base_name)

        if markdown_text:
            # 保存 Markdown 结果
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(markdown_text)
            print(f"  [OK] Saved as {base_name}.md")
            success_count += 1
        else:
            # 如果格式化失败，保存原始文本作为 Markdown 兜底
            print(f"  [!] Format failed, saving raw text as fallback")
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(f"# {base_name}\n\n{raw_text}\n")
            success_count += 1

        # 清理临时音频
        if os.path.exists(audio_path):
            os.remove(audio_path)

        print()

    # 清理临时目录
    try:
        os.rmdir(TEMP_AUDIO_DIR)
    except OSError:
        pass

    # 最终统计
    print("=" * 60)
    print(f"  [DONE] Transcription complete!")
    print(f"    Success: {success_count}")
    print(f"    Failed:  {fail_count}")
    print(f"    Output:  {OUTPUT_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    main()
