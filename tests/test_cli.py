"""CLI 冒烟测试：capsys 捕获输出。"""

from __future__ import annotations

import pytest

from pyreview.cli import main


def test_cli_prints_top_words(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--text", "a a b", "--top", "2"]) == 0
    out = capsys.readouterr().out
    assert "a" in out
    assert "b" in out
