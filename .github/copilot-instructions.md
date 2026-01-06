# Copilot / AI agent instructions for this repository

目的：帮助 AI 代理快速理解并安全地修改本仓库，聚焦可被代码自动化发现的约定与常见操作。

## 项目概览
- 这是一个轻量的 Python 学习仓库：核心文件包括 `hello.py`（简单打印示例）、`lesson1_analysis.py`（使用 `pandas` 的演示脚本）、`gitnotes.md`（常用 Git 命令）和若干笔记文档（如 `pythonlanguage.md`）。
- 设计目标：示例/教学为主，代码风格简单直观，未使用打包/框架或 CI。

## 快速启动（开发者常用命令）
- 创建并激活虚拟环境（macOS/Linux）：
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```
- 安装依赖：本仓库当前仅在 `lesson1_analysis.py` 中使用 `pandas`，所以：
  ```bash
  pip install pandas
  ```
  （若新增依赖，请添加 `requirements.txt` 并告知 reviewer）
- 运行示例：
  ```bash
  python hello.py
  python lesson1_analysis.py
  ```

## 代码/风格约定（可被自动化发现并遵循）
- 评论与输出多数使用中文；新代码若面向项目内部样例，使用中文注释或双语注释均可。
- 简单脚本风格：使用 `if __name__ == "__main__":` 作为入口（见 `lesson1_analysis.py`）。
- 在示例脚本中，打印输出会用明显的分隔符标注（例如：`=== df.head() ===`），新增示例请尽量保持相同可读输出。
- 导入惯例：`import pandas as pd`（遵循常见别名风格）。

## 变更与贡献建议（AI 代理行为）
- 若要添加第三方依赖：
  - 更新或新增 `requirements.txt`，并在 `README.md` 中补充安装说明。
  - 提交说明应包含新增依赖及用途。
- 仓库目前无测试框架：不要在没有明确指示的情况下擅自添加大型测试/CI 配置；如需添加，请先说明变更范围和理由。
- 对教学示例的重构应保持代码易读、保留示例输出；若修改了示例行为，请在 PR 描述中列出对比（原始 vs 新）。

## 发现点与搜索提示（帮助快速定位相关代码）
- 查找 pandas 示例：搜索 `import pandas` 或 `DataFrame`，典型位置：`lesson1_analysis.py`。
- 查找输出分隔符：搜索 `===`（这类字符串用于标注示例输出）。
- 查看 git 操作说明：`gitnotes.md`（包含常用命令，例如 `git push origin main`）。

## 合并已有 `.github` 指令（如果存在）
- 如果仓库将来已有 `.github/copilot-instructions.md`，请在合并时：
  - 保留任何仓库特定的安全/合规规则（例如私有凭证、敏感路径）。
  - 将本文件中的“可执行命令”和“约定”并入，避免覆盖现有政策性条款。

---

需要我把这个文件调整为英文版，或把依赖写入 `requirements.txt` 并创建一个简单 `tests/` 框架示例吗？请告诉我你的偏好或缺失的细节。