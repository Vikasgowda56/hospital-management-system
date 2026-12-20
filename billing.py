from database import connect_db
from decimal import Decimal, InvalidOperation


# 1. GENERATE BILL
def create_bill():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        aid = int(input("Enter appointment ID: "))

        cursor.execute("""
            SELECT d.consultation_fee
            FROM appointments a
            JOIN doctors d ON a.doctor_id = d.doctor_id
            WHERE a.appointment_id = %s
        """, (aid,))

        result = cursor.fetchone()

        if not result:
            print("Appointment not found!")
            return

        amount = result[0]

        cursor.execute("""
            INSERT INTO bills (appointment_id, total_amount)
            VALUES (%s, %s)
        """, (aid, amount))

        db.commit()

        print("\nBill generated successfully!")
        print("Bill ID:", cursor.lastrowid)
        print("Total Amount: Rs.", amount)

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 2. VIEW ALL BILLS
def view_bills():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        cursor.execute("""
            SELECT b.bill_id, p.name, b.total_amount,
                   b.paid_amount, b.payment_status
            FROM bills b
            JOIN appointments a ON b.appointment_id = a.appointment_id
            JOIN patients p ON a.patient_id = p.patient_id
        """)

        records = cursor.fetchall()

        print("\n===== BILL RECORDS =====")

        for b in records:
            print("-------------------------")
            print("Bill ID:", b[0])
            print("Patient:", b[1])
            print("Total:", b[2])
            print("Paid:", b[3])
            print("Status:", b[4])

        if not records:
            print("No bills found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 3. RECORD PAYMENT
def record_payment():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        bid = int(input("Enter bill ID: "))
        amount = Decimal(input("Enter payment amount: "))
        method = input("Payment method (Cash/Card/UPI): ").strip().capitalize()

        if amount <= 0:
            print("Payment must be greater than zero.")
            return

        if method not in ("Cash", "Card", "Upi"):
            print("Invalid payment method!")
            return

        cursor.execute("""
            SELECT total_amount, paid_amount
            FROM bills
            WHERE bill_id = %s
            FOR UPDATE
        """, (bid,))

        bill = cursor.fetchone()

        if not bill:
            print("Bill not found!")
            return

        total = Decimal(str(bill[0]))
        paid = Decimal(str(bill[1]))
        balance = total - paid

        if amount > balance:
            print("Payment exceeds remaining balance!")
            return

        cursor.execute("""
            INSERT INTO payments (bill_id, amount, payment_method)
            VALUES (%s, %s, %s)
        """, (bid, amount, method))

        new_paid = paid + amount

        if new_paid == total:
            status = "Paid"
        else:
            status = "Partial"

        cursor.execute("""
            UPDATE bills
            SET paid_amount = %s, payment_status = %s
            WHERE bill_id = %s
        """, (new_paid, status, bid))

        db.commit()

        print("\nPayment recorded successfully!")
        print("Total:", total)
        print("Paid:", new_paid)
        print("Remaining:", total - new_paid)
        print("Status:", status)

    except (InvalidOperation, ValueError):
        db.rollback()
        print("Enter valid numeric values.")

    except Exception as e:
        db.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        db.close()


# 4. VIEW PAYMENT HISTORY
def payment_history():

    db = connect_db()
    if db is None:
        return

    cursor = db.cursor()

    try:
        bid = int(input("Enter bill ID: "))

        cursor.execute("""
            SELECT payment_id, amount, payment_method, payment_date
            FROM payments
            WHERE bill_id = %s
            ORDER BY payment_date
        """, (bid,))

        records = cursor.fetchall()

        print("\n===== PAYMENT HISTORY =====")

        for p in records:
            print("Payment ID:", p[0])
            print("Amount:", p[1])
            print("Method:", p[2])
            print("Date:", p[3])
            print("----------------------")

        if not records:
            print("No payments found.")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        db.close()