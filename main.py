"""
Hospital Appointment & Billing System
Main Application
"""

# Import custom modules
from database import create_tables
from doctor import add_doctor, view_doctors
from patient import add_patient, search_patients, get_patients, print_patients
from appointment import (
    book_appointment,
    cancel_appointment,
    view_appointments,
    patient_history,
)
from billing import generate_bill
from reports import doctor_summary, daily_report
from exceptions import (
    DoctorNotFoundError,
    PatientNotFoundError,
    AppointmentNotFoundError,
    DoctorFullError,
    InvalidDateError,
)
from datetime import datetime

# Global variable
daily_revenue_target = 0


def display_menu():
    """Display the application menu."""

    print("\n===== HOSPITAL SYSTEM =====")
    print("1. Add Doctor")
    print("2. View Doctors")
    print("3. Register Patient")
    print("4. View / Search Patients")
    print("5. Book Appointment")
    print("6. Cancel Appointment")
    print("7. View Appointments / Patient History")
    print("8. Generate Bill")
    print("9. Doctor Summary")
    print("10. Daily Report")
    print("11. Set Daily Revenue Target")
    print("12. Exit")


def add_new_doctor():
    """Collect doctor details from the user."""

    name = input("Enter doctor name: ").strip()
    specialization = input("Enter specialization: ").strip()
    fee = float(input("Enter consultation fee: "))

    if not name or not specialization or fee <= 0:
        print("Invalid details. Name, specialization and a fee above 0 are required.")
        return

    add_doctor(name, specialization, fee)


def register_new_patient():
    """Collect patient details from the user."""

    name = input("Enter patient name: ").strip()
    age = int(input("Enter age: "))
    phone = input("Enter phone number (10 digits): ").strip()

    if not name or age <= 0 or age > 120:
        print("Invalid name or age.")
        return

    if not (phone.isdigit() and len(phone) == 10):
        print("Phone number must have exactly 10 digits.")
        return

    add_patient(name, age, phone)


def find_patients():
    """Show all patients, or search by name / phone."""

    keyword = input("Enter name or phone to search (Enter for all): ").strip()

    if keyword:
        print_patients(search_patients(keyword))
    else:
        print_patients(get_patients())


def book_new_appointment():
    """Collect appointment details from the user."""

    view_doctors()
    doctor_id = int(input("Enter doctor ID: "))

    print_patients(get_patients())
    patient_id = int(input("Enter patient ID: "))

    date_text = input("Enter date (YYYY-MM-DD): ").strip()

    book_appointment(patient_id, doctor_id, date_text)


def cancel_existing_appointment():
    """Cancel an appointment after confirmation."""

    view_appointments()
    appointment_id = int(input("Enter appointment ID to cancel: "))

    confirm = input("Are you sure? (y/n): ").strip().lower()

    if confirm == "y":
        cancel_appointment(appointment_id)
    else:
        print("Cancel stopped.")


def show_appointments():
    """Show all appointments, or the history of one patient."""

    text = input("Enter patient ID for history (Enter for all): ").strip()

    if text:
        patient_history(int(text))
    else:
        view_appointments()


def process_bill():
    """Generate a bill with optional medicine charges."""

    view_appointments()
    appointment_id = int(input("Enter appointment ID: "))

    text = input("Enter medicine charges separated by commas (Enter for none): ").strip()

    # map() converts every piece of text into a number
    charges = list(map(float, text.split(","))) if text else []

    generate_bill(appointment_id, *charges)


def show_daily_report():
    """Show the report for a date."""

    date_text = input("Enter date (YYYY-MM-DD) (Enter for today): ").strip()

    if not date_text:
        date_text = datetime.now().strftime("%Y-%m-%d")

    daily_report(date_text, daily_revenue_target)


def set_revenue_target():
    """Set the daily revenue target."""

    global daily_revenue_target

    daily_revenue_target = float(input("Enter daily revenue target: "))

    print(f"Daily revenue target set to Rs. {daily_revenue_target:.2f}")


def main():
    """Run the menu loop."""

    create_tables()

    while True:

        display_menu()

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                add_new_doctor()

            elif choice == "2":
                view_doctors()

            elif choice == "3":
                register_new_patient()

            elif choice == "4":
                find_patients()

            elif choice == "5":
                book_new_appointment()

            elif choice == "6":
                cancel_existing_appointment()

            elif choice == "7":
                show_appointments()

            elif choice == "8":
                process_bill()

            elif choice == "9":
                doctor_summary()

            elif choice == "10":
                show_daily_report()

            elif choice == "11":
                set_revenue_target()

            elif choice == "12":
                print("Thank you for using Hospital System!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid input. Please enter the correct type of value.")

        except (
            DoctorNotFoundError,
            PatientNotFoundError,
            AppointmentNotFoundError,
            DoctorFullError,
            InvalidDateError,
        ) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()