# week1-assessment
Project Status: Completed Week 1 Python, API, Data Analysis, and Git workflow tasks.

## Folder Structure
- `data/`: Employee and department CSV/JSON datasets (`employees.csv`, `departments.csv`, `high_earners.csv`, `employees.json`).
- `notebooks/`: Jupyter notebook (`analysis.ipynb`) with data analysis and chart insights.
- `reports/`: Generated Matplotlib charts (`chart1_bar_avg_salary.png` to `chart4_line_budget_vs_max.png`).
- `src/`: Python scripts for Tasks 1–3 (`task1.py`, `task2.py`, `task3.py`) and exported notebook script (`analysis.py`).

## Setup & Usage
1. Create and activate the virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your `API_KEY` to a local `.env` file and run the scripts:
   ```bash
   python src/task1.py
   python src/task2.py
   python src/task3.py
   ```
