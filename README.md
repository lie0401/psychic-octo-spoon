# pyreview · 28 天 Python 复习工作区

配合《Python 复习指南》使用。所有命令都在**项目根目录**执行。

## 每天的三条命令

```bash
uv sync                  # 第一次 / 改过依赖后：同步虚拟环境
uv run pytest            # 跑测试（带覆盖率）
uv run ruff check . --fix && uv run ruff format .
uv run mypy src tests    # 严格类型检查
```

## 目录

```
python-review/
├── pyproject.toml        # 依赖 + ruff/mypy/pytest 配置
├── .venv/                # uv 创建，别提交
├── src/pyreview/         # 包代码：calc.py 是练习区，cli.py 是入口
└── tests/                # pytest 用例
```

## 建议的用法

- D2–D7：直接在 `src/pyreview/calc.py` 里加函数，在 `tests/` 里加用例。
- D15–D17：新建 `src/pyreview/models.py` 写 OOP / dataclass。
- D18–D21：拆包、补注解、`uv run mypy` 必须全绿。
- D22–D24：新建 `src/pyreview/async_demo.py`，用 `asyncio` + `httpx`。
- D27：`uv add fastapi "uvicorn[standard]"`，做 CRUD。

## 常用依赖开关

```bash
uv add httpx pydantic              # 已在依赖里
uv add fastapi "uvicorn[standard]" # 第 4 周做 API 时
uv add pandas matplotlib           # P2 数据报告时
uv add --dev pytest pytest-cov ruff mypy pre-commit  # 已在 dev 组里
```
