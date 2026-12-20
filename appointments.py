from database import connect_db


# 1. BOOK APPOINTMENT
def book_appointment():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        print("\n===== BOOK APPOINTMENT =====")

        pid = int(input("Patient ID: "))
        did = int(input("Doctor ID: "))
        date = input("Appointment date (YYYY-MM-DD): ")
        time = input("Appointment time (HH:MM:SS): ")

        query = """
            INSERT INTO appointments
            (patient_id, doctor_id, appointment_date,
             appointment_time)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (pid, did, date, time))
        db.commit()

        print("\nAppointment booked successfully!")
        print("Appointment ID:", cursor.lastrowid)

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 2. VIEW ALL APPOINTMENTS
def view_appointments():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        query = """
            SELECT a.appointment_id, p.name, d.name,
                   a.appointment_date, a.appointment_time,
                   a.status
            FROM appointments a
            JOIN patients p ON a.patient_id = p.patient_id
            JOIN doctors d ON a.doctor_id = d.doctor_id
        """

        cursor.execute(query)
        records = cursor.fetchall()

        print("\n===== APPOINTMENT RECORDS =====")

        if records:
            for a in records:
                print("\n--------------------------")
                print("Appointment ID:", a[0])
                print("Patient:", a[1])
                print("Doctor:", a[2])
                print("Date:", a[3])
                print("Time:", a[4])
                print("Status:", a[5])
        else:
            print("No appointments found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 3. UPDATE APPOINTMENT STATUS
def update_appointment():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        aid = int(input("Appointment ID: "))
        status = input(
            "New status (Scheduled/Completed/Cancelled): "
        ).strip().capitalize()

        if status not in ("Scheduled", "Completed", "Cancelled"):
            print("Invalid status!")
            return

        query = """
            UPDATE appointments
            SET status = %s
            WHERE appointment_id = %s
        """

        cursor.execute(query, (status, aid))
        db.commit()

        if cursor.rowcount > 0:
            print("Appointment updated successfully!")
        else:
            print("Appointment not found or unchanged.")

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 4. SEARCH APPOINTMENTS BY PATIENT
def search_appointments():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        pid = int(input("Enter patient ID: "))

        query = """
            SELECT a.appointment_id, p.name, d.name,
                   a.appointment_date, a.appointment_time,
                   a.status
            FROM appointments a
            JOIN patients p ON a.patient_id = p.patient_id
            JOIN doctors d ON a.doctor_id = d.doctor_id
            WHERE a.patient_id = %s
        """

        cursor.execute(query, (pid,))
        records = cursor.fetchall()

        if records:
            for a in records:
                print("\nAppointment ID:", a[0])
                print("Patient:", a[1])
                print("Doctor:", a[2])
                print("Date:", a[3])
                print("Time:", a[4])
                print("Status:", a[5])
        else:
            print("No appointments found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()