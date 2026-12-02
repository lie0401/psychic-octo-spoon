"""命令行入口：`uv run pyreview` 或 `uv run pyreview --text "..."`。"""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .calc import top_n, word_count


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pyreview", description="28 天复习计划的小工具")
    parser.add_argument("--version", action="version", version=f"pyreview {__version__}")
    parser.add_argument("--text", default="hello world hello python", help="要统计的文本")
    parser.add_argument("--top", type=int, default=3, help="取前 N 个高频词")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    counts = word_count(args.text)
    for word, times in top_n(counts, args.top):
        print(f"{word:<12}{times:>4}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
