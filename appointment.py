"""
Appointment Module
Handles booking, cancelling, and viewing appointments.
"""

from datetime import datetime

from database import get_connection
from doctor import get_doctor
from patient import get_patient
from exceptions import (
    AppointmentNotFoundError,
    DoctorFullError,
    InvalidDateError,
)

# Maximum appointments a doctor can have in one day
MAX_PER_DAY = 5


def validate_date(date_text):
    """Check the date format (YYYY-MM-DD) and make sure it is not in the past."""

    try:
        date_obj = datetime.strptime(date_text, "%Y-%m-%d")
    except ValueError:
        raise InvalidDateError("Invalid date. Use the format YYYY-MM-DD.")

    if date_obj.date() < datetime.now().date():
        raise InvalidDateError("Appointment date cannot be in the past.")

    return date_text


def count_doctor_appointments(doctor_id, date_text):
    """Count booked appointments for a doctor on a given date."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM appointments "
        "WHERE doctor_id = ? AND date = ? AND status = 'Booked'",
        (doctor_id, date_text)
    )
    count = cursor.fetchone()[0]

    conn.close()

    return count


def book_appointment(patient_id, doctor_id, date_text):
    """Book an appointment after checking patient, doctor, date, and limit."""

    # These raise errors if something is wrong
    patient = get_patient(patient_id)
    doctor = get_doctor(doctor_id)
    validate_date(date_text)

    if count_doctor_appointments(doctor_id, date_text) >= MAX_PER_DAY:
        raise DoctorFullError(
            f"Dr. {doctor['name']} is fully booked on {date_text}."
        )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO appointments (patient_id, doctor_id, date) VALUES (?, ?, ?)",
        (patient_id, doctor_id, date_text)
    )

    appointment_id = cursor.lastrowid

    conn.commit()
    conn.close()

    print(
        f"Appointment booked! ID: {appointment_id} | "
        f"{patient['name']} with Dr. {doctor['name']} on {date_text}"
    )

    return appointment_id


def cancel_appointment(appointment_id):
    """Cancel an appointment (status changes to 'Cancelled')."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT status FROM appointments WHERE id = ?",
        (appointment_id,)
    )
    row = cursor.fetchone()

    if row is None:
        conn.close()
        raise AppointmentNotFoundError(
            f"Appointment with ID {appointment_id} not found."
        )

    if row[0] == "Cancelled":
        conn.close()
        print("This appointment is already cancelled.")
        return

    cursor.execute(
        "UPDATE appointments SET status = 'Cancelled' WHERE id = ?",
        (appointment_id,)
    )

    conn.commit()
    conn.close()

    print("Appointment cancelled successfully!")


def get_appointments(patient_id=None):
    """Return appointments with patient and doctor names (uses SQL JOIN)."""

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        SELECT a.id, p.name, d.name, d.specialization, a.date, a.status, d.fee
        FROM appointments a
        JOIN patients p ON a.patient_id = p.id
        JOIN doctors d ON a.doctor_id = d.id
    """

    if patient_id is None:
        cursor.execute(query + " ORDER BY a.date")
    else:
        cursor.execute(query + " WHERE p.id = ? ORDER BY a.date", (patient_id,))

    rows = cursor.fetchall()

    conn.close()

    return [
        {
            "id": r[0],
            "patient": r[1],
            "doctor": r[2],
            "specialization": r[3],
            "date": r[4],
            "status": r[5],
            "fee": r[6],
        }
        for r in rows
    ]


def print_appointments(appointments):
    """Display a list of appointments in a table."""

    if not appointments:
        print("No appointments found.")
        return

    print("\n" + "=" * 80)
    print(
        f'{"ID":<5}{"Patient":<16}{"Doctor":<16}'
        f'{"Specialization":<16}{"Date":<13}{"Status":<10}'
    )
    print("=" * 80)

    for appt in appointments:
        print(
            f'{appt["id"]:<5}{appt["patient"]:<16}{appt["doctor"]:<16}'
            f'{appt["specialization"]:<16}{appt["date"]:<13}{appt["status"]:<10}'
        )

    print("=" * 80)


def view_appointments():
    """Display all appointments."""

    print_appointments(get_appointments())


def patient_history(patient_id):
    """Display all appointments of one patient."""

    patient = get_patient(patient_id)

    print(f"\nHistory of {patient['name']} (ID: {patient['id']})")

    print_appointments(get_appointments(patient_id))