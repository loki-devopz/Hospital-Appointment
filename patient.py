"""
Patient Module
Handles patient records (register, view, search).
"""

from database import get_connection
from exceptions import PatientNotFoundError


def add_patient(name, age, phone):
    """Register a new patient."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO patients (name, age, phone) VALUES (?, ?, ?)",
        (name, age, phone)
    )

    patient_id = cursor.lastrowid

    conn.commit()
    conn.close()

    print(f"Patient {name} registered successfully! (ID: {patient_id})")


def add_multiple_patients(*patient_list):
    """Register many patients at once using variable arguments."""

    for name, age, phone in patient_list:
        add_patient(name, age, phone)

    print("Multiple patients registered successfully!")


def _rows_to_dicts(rows):
    """Convert database rows into a list of dictionaries."""

    return [
        {"id": r[0], "name": r[1], "age": r[2], "phone": r[3]}
        for r in rows
    ]


def get_patients():
    """Return all patients as a list of dictionaries."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, name, age, phone FROM patients")
    rows = cursor.fetchall()

    conn.close()

    return _rows_to_dicts(rows)


def get_patient(patient_id):
    """Return one patient as a dictionary. Raise an error if not found."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, age, phone FROM patients WHERE id = ?",
        (patient_id,)
    )
    row = cursor.fetchone()

    conn.close()

    if row is None:
        raise PatientNotFoundError(f"Patient with ID {patient_id} not found.")

    return _rows_to_dicts([row])[0]


def search_patients(keyword):
    """Search patients by name or phone number."""

    conn = get_connection()
    cursor = conn.cursor()

    pattern = f"%{keyword}%"

    cursor.execute(
        "SELECT id, name, age, phone FROM patients WHERE name LIKE ? OR phone LIKE ?",
        (pattern, pattern)
    )
    rows = cursor.fetchall()

    conn.close()

    return _rows_to_dicts(rows)


def print_patients(patients):
    """Display a list of patients in a table."""

    if not patients:
        print("No patients found.")
        return

    print("\n" + "=" * 55)
    print(f'{"ID":<5}{"Name":<20}{"Age":>5}{"Phone":>20}')
    print("=" * 55)

    for pat in patients:
        print(
            f'{pat["id"]:<5}'
            f'{pat["name"]:<20}'
            f'{pat["age"]:>5}'
            f'{pat["phone"]:>20}'
        )

    print("=" * 55)


def view_patients():
    """Display all patients."""

    print_patients(get_patients())