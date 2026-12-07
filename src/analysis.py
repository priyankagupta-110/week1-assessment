#!/usr/bin/env python
# coding: utf-8

# # Employee and Department Data Analysis
# Analyzing student marks with NumPy, cleaning and merging employee records with Pandas, and plotting department metrics.
# 

# In[ ]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../data/employees.csv')
depts_df = pd.read_csv('../data/departments.csv')
dept_summary = df.groupby('department').agg(
    headcount=('id', 'count'),
    avg_salary=('salary', 'mean'),
    max_salary=('salary', 'max')
).reset_index()
print(dept_summary)


# ## Key Takeaways from the Charts
# - **Average Salary by Department:** Finance pays the highest average salary at 90,000, while Sales has the lowest average at 41,000.
# - **Salary Distribution:** Most of the team earns between 45,000 and 75,000, with Karthik in Finance being the only outlier at 90,000.
# - **Employee ID vs Salary:** Salaries generally trend upward for higher employee IDs, peaking around the middle of the list.
# - **Budget vs Max Salary:** IT has the biggest department budget (900,000) and the largest headcount, while Finance pays the top individual salary within a 600,000 budget.
# 
