"""pytest 示例：参数化、异常断言、fixture —— 对照文档 3.14 节。"""

from __future__ import annotations

import pytest

from pyreview.calc import divide, top_n, word_count


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(10, 2, 5.0), (9, 3, 3.0), (-6, 3, -2.0), (1, 4, 0.25)],
)
def test_divide(a: float, b: float, expected: float) -> None:
    assert divide(a, b) == expected


def test_divide_by_zero() -> None:
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


@pytest.fixture
def counts() -> dict[str, int]:
    return {"a": 3, "b": 1, "c": 1}


def test_top_n_orders_by_count_then_name(counts: dict[str, int]) -> None:
    assert top_n(counts, 2) == [("a", 3), ("b", 1)]


def test_word_count_ignores_case_and_punctuation() -> None:
    assert word_count("Hello, hello! World.") == {"hello": 2, "world": 1}
