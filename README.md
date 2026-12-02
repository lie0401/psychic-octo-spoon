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
├── tests/                # pytest 用例
└── notes/                # 复习笔记（每天一条，跟着代码一起提交）
```

## 笔记怎么写

- 入口：[`notes/00-索引.md`](notes/00-索引.md)，里面有 28 天打卡表。
- 每天复制 `notes/templates/每日模板.md`，另存为 `notes/dayNN-主题.md`。
- 三条原则：用自己的话、记「为什么」、必须留一个「坑」。
- VS Code / PyCharm 里直接编辑 Markdown 就能预览；以后想用 Obsidian，把 `notes/` 作为 vault 打开即可。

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
