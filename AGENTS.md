# Repository Guidelines

## Project Structure & Module Organization

This repository contains AI for Software Engineering coursework, organized by week rather than as one application.

- `Week_03_Prompting/Assignments/`: prompting experiments, SQL evaluation, analysis scripts, CSV datasets, and figures.
- `Week_04_Requirements/Task_1/`: LangGraph requirements workflow, corpus data, tests, and generated outputs.
- `Week_05_Designing/Tasks/`: design reports, an architecture decision record, and input descriptions.
- `Week_06_Implementation/Assignments/`: repository chunking, embedding, retrieval, and code generation. The playground package and its separate `tests/` directory are under `Task_1/AI4SE_Playground/playground/`.
- `Week_08_Dissecting/Assignments/`: assignment specifications; `Assessments/` contains assessment reports.

Most scripts and `test_*.py` files live together in their task directory. Keep datasets, figures, and reports with the relevant task.

## Build, Test, and Development Commands

There is no repository-wide build command. Use task-local dependencies and READMEs. Examples assume PowerShell from the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r Week_04_Requirements/Task_1/requirements.lock.txt
python -m unittest discover -s Week_03_Prompting/Assignments/Task_3 -p "test_*.py" -v
python -m unittest discover -s Week_06_Implementation/Assignments/Task_2 -p "test_*.py" -v
python Week_06_Implementation/Assignments/Task_5/solve_tasks.py --dry-run
```

These commands create an environment, install Week 04 dependencies, run individual test suites, and inspect the generation pipeline without API calls or playground edits.

## Coding Style & Naming Conventions

Use four-space Python indentation, `snake_case` for functions and modules, `PascalCase` for classes, and `UPPER_CASE` for constants. Follow surrounding code and preserve public signatures required by assignments. Use `pathlib.Path` for filesystem paths. No shared formatter or linter configuration is present.

## Testing Guidelines

Existing tests use standard-library `unittest`. Name files `test_*.py` and methods `test_<behavior>`. Run discovery against the changed task; task modules often rely on local imports. Cover changed behavior and edge cases, mocking API responses for offline tests. No repository-wide coverage threshold is configured.

## Commit & Pull Request Guidelines

History uses short, week-focused subjects such as `Week 08 assignments`; follow that style with a specific change summary. Keep commits scoped to one task. PR descriptions should identify the week/task, explain changes, and list validation commands and results. Link relevant issues when available and include figures when visual outputs change.

## Assignment & Configuration Rules

Read the relevant assignment Markdown before editing; preserve required model constraints and submission artifacts. Keep explanations short and state assumptions. Store credentials in local environment variables or ignored `.env` files; never commit API keys, virtual environments, or caches.
