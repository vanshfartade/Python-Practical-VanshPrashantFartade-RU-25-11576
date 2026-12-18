# Python programming practicals

**Name** — Vansh Prashant Fartade  
**Roll number** — RU-25-11576

| Unit | First practical | Second practical |
| --- | --- | --- |
| 1 | [1.1 Number theory and patterns](Unit_1/q1_1_number_suite.py) | [1.3 Student gradebook](Unit_1/q1_3_gradebook.py) |
| 2 | [2.2 Recursion and data transformation](Unit_2/q2_2_recursive_toolkit.py) | [2.3 Scientific calculator](Unit_2/q2_3_calculator.py) |
| 3 | [3.1 Multi-account banking](Unit_3/q3_1_banking.py) | [3.2 University payroll](Unit_3/q3_2_payroll.py) |
| 4 | [4.1 Server log analysis](Unit_4/q4_1_log_analyzer.py) | [4.3 NumPy sales matrix](Unit_4/q4_3_sales_matrix.py) |
| 5 | [5.1 Sales data cleaning](Unit_5/q5_1_sales_cleaning.py) | [5.2 Student performance charts](Unit_5/q5_2_student_report.py) |

## Running a practical

Use Python 3. Install the libraries for Units 4 and 5 once, then run any listed script from the repository root.

```bash
python -m pip install numpy pandas matplotlib
python Unit_1/q1_1_number_suite.py
python Unit_5/q5_2_student_report.py
```

The programs use sample data or prompt for input. Files are written beside their scripts. The banking menu uses six-digit account numbers and keeps transactions in memory for one session.

Grades use overall percentage thresholds of 80 for A, 70 for B, 60 for C and 40 for D. Scores below 40 earn F. The gradebook separately counts students with at least 40 in every subject.

[Subject averages](Unit_5/subject_averages.png) · [Grade distribution](Unit_5/grade_distribution.png) · [Percentage histogram](Unit_5/percentage_histogram.png)
