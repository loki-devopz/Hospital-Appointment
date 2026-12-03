# Employee Payroll & Attendance System

A console-based Python application for managing employees, recording attendance, calculating monthly salaries, and generating a payroll report. Data is stored in an SQLite database.

## Features

- Set working days and a total payroll budget for the month
- Add, view, update (salary), and delete employees
- Mark attendance (days present) for each employee
- Calculate net salary with PF (12%), tax (5%), and a 10% bonus for full attendance
- View a monthly payroll report with total payroll, average salary, and report date
- Receive a warning when total payroll exceeds the budget
- View a department-wise summary (employee count, total salary, average salary)

## Project Structure

```text
.
|-- README.md
`-- PayrollSystem/
    |-- main.py
    |-- database.py
    |-- employee.py
    |-- calculations.py
    `-- reports.py
```

- `main.py` - Runs the interactive menu and coordinates the application.
- `database.py` - Creates the SQLite connection and tables.
- `employee.py` - Employee records, attendance, and department summary.
- `calculations.py` - Salary, PF, tax, and bonus calculations.
- `reports.py` - Formats and displays the payroll report.

## Requirements

- Python 3.x

No external packages are required. SQLite support (`sqlite3`) is built into Python.

## Getting Started

1. Open a terminal in the project directory.
2. Change to the application folder:

```bash
cd PayrollSystem
```

3. Run the program:

```bash
python main.py
```

The database file `payroll.db` is created automatically on the first run.

## Using the Application

| Option | Action |
|---|---|
| 1 | Set working days and payroll budget |
| 2 | Add an employee |
| 3 | View all employees |
| 4 | Mark attendance |
| 5 | Update an employee's salary |
| 6 | Delete an employee |
| 7 | View the payroll report |
| 8 | View the department summary |
| 9 | Exit the application |

## Salary Calculation

```text
Earned salary = (basic salary / working days) x days present
Bonus         = 10% of earned salary (only if present on all working days)
PF            = 12% of earned salary
Tax           = 5% of earned salary
Net salary    = earned + bonus - PF - tax
```

## Database Tables

```text
employees:  id, name, department, basic_salary
attendance: id, employee_id, days_present
```

## Concepts Used

- Modules and imports
- `global` variables
- `*args`
- `lambda` functions
- `map()`
- List and dictionary comprehensions
- `statistics.mean`
- `datetime`
- f-string table formatting
- SQLite (`CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`, `GROUP BY`)
- `try/except` input validation