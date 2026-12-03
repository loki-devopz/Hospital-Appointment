"""
Billing Module
Handles bill calculation (doctor fee, medicines, discount, GST).
"""

from datetime import datetime

from database import get_connection
from exceptions import AppointmentNotFoundError

# Lambda functions
gst = lambda amount: amount * 0.05                  # 5% GST
senior_discount = lambda amount: amount * 0.10      # 10% senior citizen discount
is_senior = lambda age: age >= 60


def calculate_total(*charges):
    """Calculate the total of multiple charges."""

    return sum(charges)


def apply_gst(amounts):
    """Calculate GST for every amount using map()."""

    return list(map(gst, amounts))


def calculate_bill(doctor_fee, patient_age, *medicine_charges):
    """Calculate the final bill for one visit."""

    subtotal = calculate_total(doctor_fee, *medicine_charges)

    # Senior citizens get a discount
    discount = senior_discount(subtotal) if is_senior(patient_age) else 0

    taxable = subtotal - discount
    gst_amount = gst(taxable)
    total = taxable + gst_amount

    return {
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "gst": round(gst_amount, 2),
        "total": round(total, 2),
    }


def get_bill_details(appointment_id):
    """Get the appointment details needed for billing (uses SQL JOIN)."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT a.id, p.name, p.age, d.name, d.fee, a.date, a.status
        FROM appointments a
        JOIN patients p ON a.patient_id = p.id
        JOIN doctors d ON a.doctor_id = d.id
        WHERE a.id = ?
    """, (appointment_id,))
    row = cursor.fetchone()

    conn.close()

    if row is None:
        raise AppointmentNotFoundError(
            f"Appointment with ID {appointment_id} not found."
        )

    return {
        "id": row[0],
        "patient": row[1],
        "age": row[2],
        "doctor": row[3],
        "fee": row[4],
        "date": row[5],
        "status": row[6],
    }


def generate_bill(appointment_id, *medicine_charges):
    """Generate and print the bill for an appointment."""

    details = get_bill_details(appointment_id)

    if details["status"] == "Cancelled":
        print("Cannot generate a bill for a cancelled appointment.")
        return None

    bill = calculate_bill(details["fee"], details["age"], *medicine_charges)

    print("\n" + "=" * 40)
    print("           HOSPITAL BILL")
    print("=" * 40)
    print("Bill Date   :", datetime.now().strftime("%d-%m-%Y"))
    print("Appointment :", details["id"], f'({details["date"]})')
    print("Patient     :", details["patient"], f'(Age {details["age"]})')
    print("Doctor      :", f'Dr. {details["doctor"]}')
    print("-" * 40)
    print(f'Doctor Fee      : Rs. {details["fee"]:>10.2f}')

    # Print each medicine charge
    for number, charge in enumerate(medicine_charges, start=1):
        print(f"Medicine {number:<6} : Rs. {charge:>10.2f}")

    print("-" * 40)
    print(f'Subtotal        : Rs. {bill["subtotal"]:>10.2f}')

    if bill["discount"] > 0:
        print(f'Senior Discount : Rs. {bill["discount"]:>10.2f}')

    print(f'GST (5%)        : Rs. {bill["gst"]:>10.2f}')
    print(f'TOTAL           : Rs. {bill["total"]:>10.2f}')
    print("=" * 40)

    return bill


# Test the file directly
if __name__ == "__main__":
    print(calculate_bill(500, 30, 200, 100))
    print(calculate_bill(500, 65, 200, 100))
    print(calculate_total(500, 200, 100))
    print(apply_gst([500, 800]))