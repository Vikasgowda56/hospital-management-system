from billing import (
    create_bill,
    view_bills,
    record_payment,
    payment_history
)
from appointments import (
    book_appointment,
    view_appointments,
    update_appointment,
    search_appointments
)
from doctors import add_doctor, view_doctors, search_doctor
from patients import (
    register_patient,
    view_patients,
    search_patient,
    update_patient,
    delete_patient
)

while True:

    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Register Patient")
    print("2. View All Patients")
    print("3. Search Patient")
    print("4. Update Patient")
    print("5. Delete Patient")
    print("6. Add Doctor")
    print("7. View Doctors")
    print("8. Search Doctor")
    print("9. Book Appointment")
    print("10. View Appointments")
    print("11. Update Appointment")
    print("12. Search Appointments")
    print("13. Generate Bill")
    print("14. View Bills")
    print("15. Record Payment")
    print("16. Payment History")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        register_patient()

    elif choice == "2":
        view_patients()

    elif choice == "3":
        search_patient()

    elif choice == "4":
        update_patient()

    elif choice == "5":
        delete_patient()

    elif choice == "6":
        add_doctor()

    elif choice == "7":
        view_doctors()

    elif choice == "8":
        search_doctor()

    elif choice == "9":
        book_appointment()

    elif choice == "10":
        view_appointments()

    elif choice == "11":
        update_appointment()

    elif choice == "12":
        search_appointments()

    elif choice == "13":
        create_bill()

    elif choice == "14":
        view_bills()

    elif choice == "15":
        record_payment()

    elif choice == "16":
        payment_history()

    elif choice == "0":
        print("Thank you for using Hospital Management System!")
        break

    else:
        print("Invalid choice! Try again.")