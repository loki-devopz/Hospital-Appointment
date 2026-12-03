# Hospital Appointment & Billing System

A console-based Python application for managing doctors, registering and searching patients, booking and cancelling appointments, generating itemized medical bills, and viewing doctor earnings summaries. All data is persisted in a local SQLite database.

## Features

- **Doctor Management**: Add doctors with specialization and consultation fee, and view all doctors in a formatted table.
- **Patient Management**: Register patients with age (`1–120`) and 10-digit phone validation, view all patients, or search by name/phone number.
- **Appointment Scheduling**: Book appointments using `YYYY-MM-DD` dates (past dates rejected), enforce a daily limit of 5 booked appointments per doctor (`MAX_PER_DAY = 5`), cancel appointments with confirmation, and view all appointments or a single patient's history.
- **Itemized Billing**: Generate bills combining the doctor's consultation fee and comma-separated medicine charges, automatically applying a 10% senior citizen discount (age 60+) and 5% GST. Bills cannot be generated for cancelled appointments.
- **Reporting & Targets**: View a doctor-wise summary of booked appointment counts and consultation earnings, set a daily revenue target, and run the daily report. *(Note: `daily_report` in `reports.py` is currently incomplete.)*
- **Error Handling**: Uses custom exceptions (`DoctorNotFoundError`, `PatientNotFoundError`, `AppointmentNotFoundError`, `DoctorFullError`, `InvalidDateError`) and `ValueError` handling for safe CLI interaction.

## Project Structure

```text
.
├── README.md
├── main.py
├── database.py
├── doctor.py
├── patient.py
├── appointment.py
├── billing.py
├── reports.py
├── exceptions.py
└── hospital.db        # Created automatically on first run
```

- `main.py` - Runs the interactive 12-option menu, handles user input validation, and coordinates modules.
- `database.py` - Manages the SQLite connection (`hospital.db`, `PRAGMA foreign_keys = ON`) and creates database tables.
- `doctor.py` - Adds, retrieves, and displays doctor records.
- `patient.py` - Registers, retrieves, searches, and displays patient records.
- `appointment.py` - Handles appointment booking, date and daily-capacity validation, cancellation, and patient history queries.
- `billing.py` - Calculates subtotals, senior discounts, and GST, and prints formatted hospital bills.
- `reports.py` - Generates the doctor earnings summary (`doctor_summary`) and defines `daily_report` (currently incomplete at the SQL query stage).
- `exceptions.py` - Defines custom domain exceptions for missing records, full doctor schedules, and invalid dates.

## Requirements

- Python 3.x

No external packages are required. Only Python standard library modules (`sqlite3`, `datetime`, `statistics`) are used.

## Getting Started

1. Open a terminal in the project root directory.
2. Run the application:

```bash
python main.py
```

On startup, `create_tables()` automatically initializes `hospital.db` with the required tables if it does not already exist.

## Using the Application

| Option | Action |
|---|---|
| 1 | Add Doctor |
| 2 | View Doctors |
| 3 | Register Patient |
| 4 | View / Search Patients |
| 5 | Book Appointment |
| 6 | Cancel Appointment |
| 7 | View Appointments / Patient History |
| 8 | Generate Bill |
| 9 | Doctor Summary |
| 10 | Daily Report *(currently incomplete in `reports.py`)* |
| 11 | Set Daily Revenue Target |
| 12 | Exit |

## Business Rules & Validation

- **Doctor Details**: Name and specialization must be non-empty, and the consultation fee must be greater than `0`.
- **Patient Details**: Name must be non-empty, age must be between `1` and `120`, and phone number must contain exactly `10` digits.
- **Appointment Dates**: Must use the `YYYY-MM-DD` format and cannot be earlier than the current date.
- **Doctor Daily Limit**: A doctor can have at most `5` `Booked` appointments on any single date (`MAX_PER_DAY = 5`). Cancelled appointments do not count toward this limit.
- **Cancellations**: Cancelling an appointment updates its status to `'Cancelled'`. Attempting to generate a bill for a cancelled appointment is blocked.

## Billing Calculation

```text
Subtotal        = doctor fee + sum(medicine charges)
Senior Discount = 10% of subtotal (applied when patient age >= 60, otherwise 0)
Taxable Amount  = subtotal - senior discount
GST             = 5% of taxable amount
Total           = taxable amount + GST
```

## Database Tables

```text
doctors:      id (PK), name, specialization, fee
patients:     id (PK), name, age, phone
appointments: id (PK), patient_id (FK -> patients.id), doctor_id (FK -> doctors.id), date, status (default 'Booked')
```

## Concepts Used

- Modular Python structure and custom exception classes (`exceptions.py`)
- SQLite (`sqlite3`) with foreign key enforcement (`PRAGMA foreign_keys = ON`), parameterized queries, `JOIN`, `LEFT JOIN`, `GROUP BY`, and `COUNT`
- `global` state (`daily_revenue_target` in `main.py`)
- Variable-length positional arguments (`*args`) for multi-record inserts and variable medicine charges
- `lambda` expressions and `map()` (`billing.py` and `main.py`)
- List comprehensions and `enumerate()`
- `datetime` parsing and formatting
- Formatted console tables using f-strings and `try/except` error handling
