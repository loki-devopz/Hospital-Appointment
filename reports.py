"""
Reports Module
Generates the doctor summary and the daily report.
"""

from datetime import datetime
from statistics import mean

from database import get_connection
from billing import calculate_bill, calculate_total
from exceptions import InvalidDateError


def doctor_summary():
    """Show appointments count and earnings for every doctor (GROUP BY)."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT d.name, d.specialization, d.fee, COUNT(a.id)
        FROM doctors d
        LEFT JOIN appointments a
            ON a.doctor_id = d.id AND a.status = 'Booked'
        GROUP BY d.id
        ORDER BY COUNT(a.id) DESC
    """)
    rows = cursor.fetchall()

    conn.close()

    if not rows:
        print("No doctors found.")
        return

    print("\n" + "=" * 66)
    print(f'{"Doctor":<16}{"Specialization":<18}{"Appointments":>13}{"Earnings":>15}')
    print("=" * 66)

    for name, specialization, fee, count in rows:
        print(f'{name:<16}{specialization:<18}{count:>13}{count * fee:>15.2f}')

    print("=" * 66)


def daily_report(date_text, revenue_target):
    """Display the report for one date (patients, revenue, average bill)."""

    try:
        datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        raise InvalidDateError("Invalid date. Use the format YYYY-MM-DD.")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.name, p.age, d.name, d.fee
        FROM appointments a
        JOIN patients p ON a.patient_id = p.id
        JOIN doctors d ON a.doctor_id = d.id
        WHERE a.date = ? AND a.status = 'Booked'""")