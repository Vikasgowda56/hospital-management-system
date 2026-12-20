from database import connect_db


# 1. ADD DOCTOR
def add_doctor():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        print("\n===== ADD NEW DOCTOR =====")

        name = input("Doctor name: ")
        specialization = input("Specialization: ")
        phone = input("Phone number: ")
        fee = float(input("Consultation fee: "))

        query = """
            INSERT INTO doctors
            (name, specialization, phone, consultation_fee)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (name, specialization, phone, fee))
        db.commit()

        print("\nDoctor added successfully!")
        print("Doctor ID:", cursor.lastrowid)

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 2. VIEW ALL DOCTORS
def view_doctors():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        cursor.execute("SELECT * FROM doctors")
        records = cursor.fetchall()

        print("\n===== DOCTOR RECORDS =====")

        if records:
            for d in records:
                print("\n-------------------------")
                print("Doctor ID:", d[0])
                print("Name:", d[1])
                print("Specialization:", d[2])
                print("Phone:", d[3])
                print("Consultation Fee:", d[4])
        else:
            print("No doctors found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 3. SEARCH DOCTOR
def search_doctor():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        did = int(input("Enter doctor ID: "))

        cursor.execute(
            "SELECT * FROM doctors WHERE doctor_id = %s",
            (did,)
        )

        d = cursor.fetchone()

        if d:
            print("\nDoctor found!")
            print("Name:", d[1])
            print("Specialization:", d[2])
            print("Phone:", d[3])
            print("Fee:", d[4])
        else:
            print("Doctor not found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()