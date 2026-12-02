# Day 01 · 环境与工具链

**日期**：2026-12-02　　**投入**：约 90 分钟　　**状态**：✅ 完成

## 今天学了什么

1. **uv 是干什么的**：一个二进制同时管「Python 版本、虚拟环境、依赖、锁文件、工具安装」，比 pip + virtualenv + pipx 的组合少三套配置。项目里 `uv sync` 一条命令就能让任何人复现环境。
2. **虚拟环境不是可选项**：`.venv` 把项目依赖和系统 Python 隔开，`uv run xxx` 会自动用 `.venv` 里的解释器执行，不用手动 activate。
3. **工具链的分层**：解释器（Python 3.13）→ 依赖管理（uv）→ 质量工具（ruff / mypy / pytest）→ 编辑器（VS Code / PyCharm）。每层只解决一件事。

## 值得存下来的代码

```bash
uv sync                  # 按 pyproject.toml + uv.lock 还原环境
uv add httpx             # 加依赖并写入 pyproject
uv add --dev pytest      # 加开发依赖
uv run pytest -q         # 在项目环境里跑测试
uv tool install ruff     # 装到全局（独立环境，不污染项目）
```

## 踩到的坑

| 报错原文 | 根因 | 解法 |
|---|---|---|
| `schannel: AcquireCredentialsHandle failed: SEC_E_NO_CREDENTIALS` | Git 默认用 Windows 证书库（schannel），受限进程拿不到凭据 | `git config --global http.sslBackend openssl` |
| `uv` 装 Python 时超时 | `uv python install` 从 GitHub Releases 下载，本机 GitHub 时通时断 | 直接用系统 Python 3.13，`requires-python = ">=3.13"` |
| `ruff` 报 13 个 `RUF002` | 中文全角标点被判为「易混淆字符」 | 在 `[tool.ruff.lint] ignore` 里加 `RUF001/002/003` |

## 自测

- **Q：为什么项目里要用 `uv run pytest` 而不是直接 `pytest`？**
- **A：** 直接敲 `pytest` 用的是 PATH 里第一个可执行文件，可能是 Anaconda 那一套，依赖版本和项目 `.venv` 不一致，会出现「本机通过、别人跑挂」。`uv run` 锁定项目环境，结果可复现。

## 明天要补

- [ ] 把 `notes/templates/每日模板.md` 用顺手，确认每天 5 分钟能写完
- [ ] D2：类型与运算符，先做 20 道运算小测再写笔记
