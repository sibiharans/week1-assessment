# week1-assessment

Week 1 assessment covering Python core and OOP, file handling and APIs, NumPy and Pandas analysis, and a Jupyter notebook exported to a script.

Status: draft

## Setup

1. Clone the repository:
   ```powershell
   git clone https://github.com/sibiharans/week1-assessment.git
   cd week1-assessment
   ```
2. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Install the dependencies:
   ```powershell
   pip install jupyter nbconvert pandas numpy matplotlib
   ```
4. Run the analysis notebook:
   ```powershell
   jupyter notebook notebooks/analysis.ipynb
   ```
5. Or run the exported script from the repo root:
   ```powershell
   python src/analysis.py
   ```

## Project structure

```
data/        employees.csv and departments.csv
notebooks/   analysis.ipynb (Jupyter analysis)
reports/     output reports
src/         analysis.py (exported from the notebook)
```

## Findings

1. The raw data has 9 rows, including one duplicate (Meena) and two missing salaries (Arun and Karthik). The duplicate was removed and the missing salaries were filled with the median.
2. After cleaning, there are 8 employees across 4 departments, and Marketing has no employees.
3. IT is the largest team with 3 people and an average salary of about 67,667.
4. Sales and HR each have 2 people; Sales averages 54,000 and HR averages 46,500.
5. Finance has 1 person, and the median salary of 56,000 was used to fill the missing values.