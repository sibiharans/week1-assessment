import csv

import matplotlib
matplotlib.use("Agg")  # save charts without opening windows
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ---------- 1. NumPy ----------
marks = np.array([
    [78, 85, 90],
    [88, 76, 92],
    [65, 70, 80],
    [95, 89, 91],
])
print("Shape:", marks.shape)
print("Student averages (axis=1):", marks.mean(axis=1))
print("Subject averages (axis=0):", marks.mean(axis=0))

graced = marks + 5  # broadcasting: add 5 grace marks to every cell
print("After grace marks:\n", graced)

weights = np.array([0.3, 0.3, 0.4])
scores = np.dot(graced, weights)  # weighted score per student
print("Weighted scores:", scores)

# ---------- 2. Create input files ----------
with open("employees.csv", "w", newline="", encoding="utf-8") as f:
    f.write(
        "id,name,department,salary,city\n"
        "1,Arun,Sales,,Chennai\n"              # missing salary
        "2,Priya,HR,45000,Chennai\n"
        "3,Rahul,IT,60000,Bangalore\n"
        "4,Divya,IT,75000,Chennai\n"
        "5,Karthik,Finance,,Mumbai\n"          # missing salary
        "6,Meena,Sales,52000,Bangalore\n"
        "7,Suresh,IT,68000,Chennai\n"
        "8,Anitha,HR,48000,Mumbai\n"
        "6,Meena,Sales,52000,Bangalore\n"      # duplicate row
    )

with open("departments.csv", "w", newline="", encoding="utf-8") as f:
    f.write(
        "department,head,budget\n"
        "Sales,Ramesh,500000\n"
        "HR,Lakshmi,300000\n"
        "IT,Vijay,800000\n"
        "Finance,Gopal,450000\n"
        "Marketing,Nisha,350000\n"             # no employees
    )

# ---------- 3. Pandas: load and explore ----------
emp = pd.read_csv("employees.csv")
emp.info()
print(emp.describe())
print("\nIT employees (loc):\n", emp.loc[emp["department"] == "IT", ["name", "salary"]])
print("\nFirst 3 rows (iloc):\n", emp.iloc[:3])
print("\nSalary above 50000 (filter):\n", emp[emp["salary"] > 50000][["name", "salary"]])

# ---------- 4. Cleaning ----------
print("\nMissing salaries before:", emp["salary"].isna().sum())
print("Duplicate rows before:", emp.duplicated().sum())

emp = emp.drop_duplicates()
emp["salary"] = emp["salary"].fillna(emp["salary"].median())
emp["salary"] = emp["salary"].round().astype(int)
emp["id"] = emp["id"].astype(int)

print("Missing salaries after:", emp["salary"].isna().sum())
print("Rows after cleaning:", len(emp))

# ---------- 5. groupby and merge ----------
summary = emp.groupby("department").agg(
    headcount=("name", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
).reset_index()
print("\nDepartment summary:\n", summary)

depts = pd.read_csv("departments.csv")

inner = pd.merge(depts, summary, on="department", how="inner")
print("\nInner join (departments with employees):\n", inner)

left = pd.merge(depts, summary, on="department", how="left")
print("\nLeft join (all departments):\n", left)

outer = pd.merge(depts, summary, on="department", how="outer")
print("\nOuter join:\n", outer)

no_staff = outer[outer["headcount"].isna()]["department"].tolist()
print("Department with no employees:", no_staff)

full = left.fillna({"headcount": 0})

# ---------- 6. Charts ----------
# Chart 1: bar - headcount per department
fig, ax = plt.subplots()
ax.bar(full["department"], full["headcount"], label="Headcount")
ax.set_title("Headcount per Department")
ax.set_xlabel("Department")
ax.set_ylabel("Employees")
ax.legend()
fig.savefig("chart_bar.png")
plt.close(fig)
biggest = full.loc[full["headcount"].idxmax(), "department"]
print(f"\nInsight (bar): {biggest} has the largest team and {no_staff} has no employees.")

# Chart 2: histogram - salary distribution
fig, ax = plt.subplots()
ax.hist(emp["salary"], bins=5, label="Employees")
ax.set_title("Salary Distribution")
ax.set_xlabel("Salary")
ax.set_ylabel("Number of employees")
ax.legend()
fig.savefig("chart_hist.png")
plt.close(fig)
print(f"Insight (histogram): The median salary is {emp['salary'].median():,.0f}, which is the centre of the spread.")

# Chart 3: scatter - salary by employee id, one colour per department
fig, ax = plt.subplots()
for dept in emp["department"].unique():
    sub = emp[emp["department"] == dept]
    ax.scatter(sub["id"], sub["salary"], label=dept)
ax.set_title("Salary by Employee ID")
ax.set_xlabel("Employee ID")
ax.set_ylabel("Salary")
ax.legend()
fig.savefig("chart_scatter.png")
plt.close(fig)
top = emp.loc[emp["salary"].idxmax(), "name"]
print(f"Insight (scatter): {top} has the highest salary in the company.")

# Chart 4: line - weighted score per student
fig, ax = plt.subplots()
students = [f"Student {i}" for i in range(1, len(scores) + 1)]
ax.plot(students, scores, marker="o", label="Weighted score")
ax.set_title("Weighted Score per Student")
ax.set_xlabel("Student")
ax.set_ylabel("Score")
ax.legend()
fig.savefig("chart_line.png")
plt.close(fig)
print(f"Insight (line): Student {int(np.argmax(scores)) + 1} has the highest weighted score.")

# ---------- 7. Expected output lines ----------
print("Student averages:", marks.mean(axis=1).round(2).tolist())

counts = summary.set_index("department")["headcount"]
order = ["Sales", "HR", "IT", "Finance"]
print("Headcount: " + " | ".join(f"{d} {int(counts[d])}" for d in order))

print(f"Outer join: {', '.join(no_staff)} has no employees listed")