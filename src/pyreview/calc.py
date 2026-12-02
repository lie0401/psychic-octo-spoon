"""D3–D6 的练习区：写小函数 + 写测试就在这个文件里加。"""

from __future__ import annotations


def divide(a: float, b: float) -> float:
    """真除法；除数为 0 时抛 ZeroDivisionError（留给测试去断言）。"""
    if b == 0:
        raise ZeroDivisionError("除数不能为 0")
    return a / b


def word_count(text: str) -> dict[str, int]:
    """统计词频，忽略大小写与标点（D5 容器练习）。"""
    cleaned = "".join(ch.lower() if ch.isalnum() else " " for ch in text)
    counts: dict[str, int] = {}
    for word in cleaned.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def top_n(counts: dict[str, int], n: int = 3) -> list[tuple[str, int]]:
    """按次数降序取前 n 个（D4 排序 + key 函数练习）。"""
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]
