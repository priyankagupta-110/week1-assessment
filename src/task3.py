import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# PART 1: NumPy Operations
# ==========================================
marks = np.array([
    tuple([80, 85, 90]),
    tuple([65, 70, 75]),
    tuple([90, 92, 88]),
    tuple([70, 75, 80])
])

print("Marks shape:", marks.shape)
student_averages = np.mean(marks, axis=1)
subject_averages = np.mean(marks, axis=0)
print("Student averages:", np.round(student_averages, 2))
print("Subject averages:", np.round(subject_averages, 2))

# Add 5 grace marks by broadcasting (capped at 100)
grace_marks = np.clip(marks + 5, 0, 100)
print("Marks after +5 grace:\n", grace_marks)

# Compute weighted scores with np.dot
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(grace_marks, weights)
print("Weighted scores:", np.round(weighted_scores, 2))

# ==========================================
# PART 2: Pandas Inspection & Data Cleaning
# ==========================================
df = pd.read_csv("data/employees.csv")
print("\n--- DataFrame Info ---")
df.info()
print("\n--- DataFrame Describe ---")
print(df.describe())

# Demonstrate loc, iloc, and filtering
print("\nFirst row via iloc:\n", df.iloc[0])
print("\nIT department via loc:\n", df.loc[df["department"] == "IT", ["name", "salary"]])

# Load employees with 2 missing salaries and 1 duplicate row, then clean
dirty_df = df.copy()
dirty_df.loc[1, "salary"] = np.nan  # Missing salary 1
dirty_df.loc[5, "salary"] = np.nan  # Missing salary 2
dirty_df = pd.concat([dirty_df, dirty_df.iloc[[0]]], ignore_index=True)  # 1 duplicate row

# Clean: drop_duplicates, median fill, correct types
clean_df = dirty_df.drop_duplicates().copy()
median_salary = clean_df["salary"].median()
clean_df["salary"] = clean_df["salary"].fillna(median_salary).astype(int)

# ==========================================
# PART 3: GroupBy & Merges (Inner, Left, Outer)
# ==========================================
dept_summary = df.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max")
).reset_index()

print("\n--- Department Summary ---")
print(dept_summary)

headcount_str = " | ".join(f"{row['department']} {row['headcount']}" for _, row in dept_summary.iterrows())
print(f"Headcount: {headcount_str}")

depts_df = pd.read_csv("data/departments.csv")

inner_merge = pd.merge(df, depts_df, on="department", how="inner")
left_merge = pd.merge(df, depts_df, on="department", how="left")
outer_merge = pd.merge(df, depts_df, on="department", how="outer")

# List the department with no employees
empty_depts = outer_merge[outer_merge["id"].isna()]["department"].tolist()
print("Outer join: department with no employees listed ->", empty_depts)

# ==========================================
# PART 4: Matplotlib Visualizations (Saved to reports/)
# ==========================================
# 1. Bar Chart: Average Salary by Department
plt.figure(figsize=(7, 4))
plt.bar(dept_summary["department"], dept_summary["avg_salary"], color="steelblue", label="Avg Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("reports/chart1_bar_avg_salary.png")
plt.close()

# 2. Histogram: Employee Salary Distribution
plt.figure(figsize=(7, 4))
plt.hist(df["salary"], bins=4, color="teal", edgecolor="black", label="Employees")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("reports/chart2_hist_salary_dist.png")
plt.close()

# 3. Scatter Plot: Employee ID vs Salary
plt.figure(figsize=(7, 4))
plt.scatter(df["id"], df["salary"], color="darkorange", s=80, label="Employee Salary")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("reports/chart3_scatter_id_salary.png")
plt.close()

# 4. Line Chart: Department Budget vs Max Salary
merged_summary = pd.merge(dept_summary, depts_df, on="department")
plt.figure(figsize=(7, 4))
plt.plot(merged_summary["department"], merged_summary["budget"], marker="o", label="Dept Budget")
plt.plot(merged_summary["department"], merged_summary["max_salary"], marker="s", label="Max Salary")
plt.title("Department Budget vs Maximum Salary")
plt.xlabel("Department")
plt.ylabel("Amount (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("reports/chart4_line_budget_vs_max.png")
plt.close()

print("\nAll 4 charts saved to reports/ successfully!")
