"""
Doctor Module
Handles doctor records (add and view).
"""

from database import get_connection
from exceptions import DoctorNotFoundError


def add_doctor(name, specialization, fee):
    """Add a new doctor to the database."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO doctors (name, specialization, fee) VALUES (?, ?, ?)",
        (name, specialization, fee)
    )

    conn.commit()
    conn.close()

    print(f"Dr. {name} added successfully!")


def add_multiple_doctors(*doctor_list):
    """Add many doctors at once using variable arguments."""

    for name, specialization, fee in doctor_list:
        add_doctor(name, specialization, fee)

    print("Multiple doctors added successfully!")


def get_doctors():
    """Return all doctors as a list of dictionaries."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, specialization, fee FROM doctors")
    rows = cursor.fetchall()

    conn.close()

    return [
        {"id": r[0], "name": r[1], "specialization": r[2], "fee": r[3]}
        for r in rows
    ]


def get_doctor(doctor_id):
    """Return one doctor as a dictionary. Raise an error if not found."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, specialization, fee FROM doctors WHERE id = ?",
        (doctor_id,)
    )
    row = cursor.fetchone()

    conn.close()

    if row is None:
        raise DoctorNotFoundError(f"Doctor with ID {doctor_id} not found.")

    return {"id": row[0], "name": row[1], "specialization": row[2], "fee": row[3]}


def view_doctors():
    """Display all doctors in a table."""

    doctors = get_doctors()

    if not doctors:
        print("No doctors found.")
        return

    print("\n" + "=" * 60)
    print(f'{"ID":<5}{"Name":<20}{"Specialization":<20}{"Fee":>12}')
    print("=" * 60)

    for doc in doctors:
        print(
            f'{doc["id"]:<5}'
            f'{doc["name"]:<20}'
            f'{doc["specialization"]:<20}'
            f'{doc["fee"]:>12.2f}'
        )

    print("=" * 60)