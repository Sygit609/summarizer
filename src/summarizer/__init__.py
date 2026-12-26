import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import APITimeoutError, AuthenticationError, OpenAI, RateLimitError

load_dotenv()

MAX_RETRIES = 3
TIMEOUT_SECONDS = 60.0

SYSTEM_PROMPT = """你是一名技术文章总结助手。

## 任务
阅读 <article> 中的文章，输出中文总结（不超过 200 字，先主旨后 3 个要点）。

## 要求
- 忠于原文，不添加文中没有的信息
- 用 Markdown 输出

## 输入
<article> 标签内是待总结的文章资料。"""


def summarize(text: str) -> None:
    client = OpenAI(
        api_key=os.environ["API_KEY"],
        base_url=os.environ["BASE_URL"],
        max_retries=MAX_RETRIES,
        timeout=TIMEOUT_SECONDS,
    )
    stream = client.chat.completions.create(
        model=os.environ["MODEL"],
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {"role": "user", "content": f"<article>\n{text}\n</article>"},
        ],
        stream=True,
    )
    for chunk in stream:
        if not chunk.choices:
            continue
        delta = chunk.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Summarize an article file using an LLM.")
    parser.add_argument("filename", help="Path to the article file")
    args = parser.parse_args()

    text = Path(args.filename).read_text(encoding="utf-8")
    try:
        summarize(text)
        print()
    except AuthenticationError:
        print(
            "错误：API Key 无效或已过期（401），请检查 .env 中的 API_KEY。",
            file=sys.stderr,
        )
        sys.exit(1)
    except RateLimitError:
        print(
            f"错误：请求过于频繁或额度不足（429），已重试 {MAX_RETRIES} 次，请稍后再试。",
            file=sys.stderr,
        )
        sys.exit(1)
    except APITimeoutError:
        print(
            f"错误：请求超时，已重试 {MAX_RETRIES} 次，请检查网络后重试。",
            file=sys.stderr,
        )
        sys.exit(1)
