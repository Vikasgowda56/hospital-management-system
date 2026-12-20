from database import connect_db


# 1. REGISTER PATIENT
def register_patient():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        print("\n===== REGISTER NEW PATIENT =====")

        name = input("Enter name: ")
        age = int(input("Enter age: "))
        gender = input("Enter gender (Male/Female/Other): ")
        phone = input("Enter phone: ")
        address = input("Enter address: ")

        query = """
            INSERT INTO patients
            (name, age, gender, phone, address)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(query, (name, age, gender, phone, address))
        db.commit()

        print("\nPatient registered successfully!")
        print("Patient ID:", cursor.lastrowid)

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 2. VIEW ALL PATIENTS
def view_patients():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        cursor.execute("SELECT * FROM patients")
        records = cursor.fetchall()

        print("\n========== PATIENT RECORDS ==========")

        if records:
            for p in records:
                print("\n----------------------------")
                print("Patient ID:", p[0])
                print("Name:", p[1])
                print("Age:", p[2])
                print("Gender:", p[3])
                print("Phone:", p[4])
                print("Address:", p[5])
        else:
            print("No patients found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 3. SEARCH PATIENT
def search_patient():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        pid = int(input("Enter patient ID: "))

        cursor.execute(
            "SELECT * FROM patients WHERE patient_id = %s",
            (pid,)
        )

        p = cursor.fetchone()

        if p:
            print("\nPatient Found!")
            print("Name:", p[1])
            print("Age:", p[2])
            print("Gender:", p[3])
            print("Phone:", p[4])
            print("Address:", p[5])
        else:
            print("Patient not found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 4. UPDATE PATIENT
def update_patient():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        pid = int(input("Enter patient ID: "))
        phone = input("Enter new phone number: ")
        address = input("Enter new address: ")

        query = """
            UPDATE patients
            SET phone = %s, address = %s
            WHERE patient_id = %s
        """

        cursor.execute(query, (phone, address, pid))
        db.commit()

        if cursor.rowcount > 0:
            print("Patient updated successfully!")
        else:
            print("Patient not found or no changes made.")

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 5. DELETE PATIENT
def delete_patient():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        pid = int(input("Enter patient ID: "))

        cursor.execute(
            "DELETE FROM patients WHERE patient_id = %s",
            (pid,)
        )

        db.commit()

        if cursor.rowcount > 0:
            print("Patient deleted successfully!")
        else:
            print("Patient not found.")

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()