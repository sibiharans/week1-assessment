# Week 1 Assessment: Python, Data Analysis and Git

This repository contains the Week 1 assessment. It covers Python core and OOP, files and APIs, NumPy, Pandas, Matplotlib, Jupyter notebooks, and Git workflow.

## Repository structure

```
week1-assessment/
├── data/                    # Data used by the analysis notebook and script
│   ├── employees.csv
│   └── departments.csv
├── notebooks/
│   └── analysis.ipynb       # Jupyter analysis: load, clean, summarise
├── src/
│   └── analysis.py          # Notebook exported to a script with nbconvert
├── reports/                 # Output folder for reports
├── tasks/
│   ├── task1/               # Python core, OOP and error handling
│   │   ├── task1.py
│   │   └── employees.csv
│   ├── task2/               # Files, APIs and environment
│   │   ├── task2.py
│   │   ├── requirements.txt
│   │   └── employees.csv
│   └── task3/               # NumPy, Pandas and Matplotlib
│       ├── task3.py
│       ├── employees.csv
│       ├── departments.csv
│       └── chart_*.png
├── .gitignore
└── README.md
```

## Setup

Requirements: Python 3.10 or newer, Git, and a GitHub account.

1. Clone the repository and move into it:
   ```powershell
   git clone https://github.com/sibiharans/week1-assessment.git
   cd week1-assessment
   ```

2. Create and activate a virtual environment. The `venv/` folder is ignored by Git:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   If activation is blocked, allow local scripts for your user account once:
   ```powershell
   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
   ```

3. Install the dependencies:
   ```powershell
   pip install -r tasks\task2\requirements.txt
   pip install jupyter nbconvert
   ```

4. Task 2 reads an API key from a `.env` file. Create `tasks\task2\.env` with this content. The file is ignored by Git and must never be committed:
   ```
   API_KEY=your_key_here
   ```

## Running the code

Each task script reads its files from its own folder, so run each one from inside that folder.

### Task 1: Python core, OOP and errors

```powershell
cd tasks\task1
python task1.py
cd ..\..
```

Expected output:
```
Above 50000: ['Rahul', 'Divya', 'Karthik', 'Meena', 'Suresh']
Chennai: ['Arun', 'Priya', 'Divya', 'Suresh']
Error: Invalid salary: -500
Transaction finished
```

### Task 2: Files, APIs and environment (needs internet)

```powershell
cd tasks\task2
python task2.py
cd ..\..
```

Expected output:
```
Rows read: 8 | High earners: 5
1 - Leanne Graham - Sincere@april.biz
2 - Ervin Howell - Shanna@melissa.tv
3 - Clementine Bauch - Nathan@yesenia.net
/users/9999 -> 404 Not found
```

The script writes `employees.json`, `high_earners.csv` and `users.json` into `tasks\task2\`.

### Task 3: NumPy, Pandas and Matplotlib

```powershell
cd tasks\task3
python task3.py
cd ..\..
```

The script creates its own `employees.csv` (with missing salaries and a duplicate row for cleaning), `departments.csv`, and four charts: `chart_bar.png`, `chart_hist.png`, `chart_scatter.png` and `chart_line.png`.

Expected lines near the end of the output:
```
Headcount: Sales 2 | HR 2 | IT 3 | Finance 1
Outer join: Marketing has no employees listed
```

### Task 4: Analysis notebook and script

Open the notebook in Jupyter from the repository root:
```powershell
jupyter notebook notebooks/analysis.ipynb
```

Run the exported script from the repository root:
```powershell
python src/analysis.py
```

Find the Chennai rows with grep. Use Git Bash, which comes with Git for Windows (right-click the repo folder and choose **Open Git Bash here**):
```bash
grep "Chennai" data/employees.csv
```

## Analysis findings

The raw data has 9 rows, including one duplicate (Meena) and two missing salaries (Arun and Karthik). The duplicate was removed, and the missing salaries were filled with the median of 56,000.

1. After cleaning, there are 8 employees across 4 departments, and Marketing has no employees.
2. IT is the largest team with 3 people and an average salary of about 67,667.
3. Sales and HR each have 2 people. Sales averages 54,000 and HR averages 46,500.
4. Finance has 1 person.
5. The Task 3 charts show headcount per department, the salary distribution, salary by employee ID, and the weighted score per student.

## Git workflow

- `main` holds the reviewed code. Changes go through pull requests.
- `feature/analysis` holds the data, notebook, exported script and README (merged through PR #2).
- `feature/tasks` holds the Task 1 to Task 3 code and outputs.

Files that are never committed: `.env`, `venv/`, `.ipynb_checkpoints/`, `__pycache__/`, and the JSON output files. The `.gitignore` file lists them.
