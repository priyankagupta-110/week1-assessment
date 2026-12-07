# Task 4: Git, Terminal, and Notebook Workflow Summary

## 1. Repository & Branching
- Created the GitHub repository `week1-assessment` and created the feature branch `feature/analysis`.
- Organized the project into `data/`, `notebooks/`, `reports/`, and `src/` directories.
- Committed work incrementally across small steps covering Tasks 1–4.

## 2. Terminal Search & File Operations
- Searched for `"Chennai"` across `.csv` and `.py` files using `Select-String` / `grep` (`data/employees.csv` and `src/task1.py`).
- Excluded `venv/` and `.env` from version control using `.gitignore`.

## 3. Jupyter Notebook & Script Export
- Created `notebooks/analysis.ipynb` with Markdown headers, Pandas grouping analysis, and 1-sentence insights for each Matplotlib chart.
- Exported the notebook to a Python script at `src/analysis.py` using:
  ```bash
  jupyter nbconvert --to script notebooks/analysis.ipynb --output-dir src
  ```

## 4. Pull Request, Merge Conflict & Documentation
- Added project overview, folder structure, and setup instructions to `README.md`.
- Opened Pull Request `#1` from `feature/analysis` into `main`, resolved a deliberate merge conflict in `README.md`, and merged the changes into `main`.
- Verified the branch and merge history using `git log --oneline --graph --all`.
