Hospital Management System

A Python and MySQL-based Hospital Management System that helps manage hospital operations through a simple command-line interface.

Project Overview

The Hospital Management System is designed to simplify hospital record management. It allows users to manage patients, doctors, appointments, billing, and payments using Python and MySQL.

Technologies Used

- Programming Language: Python 3.12
- Database: MySQL
- Database Connector: MySQL Connector for Python
- IDE: Visual Studio Code
- Database Tool: MySQL Workbench

Features

1. Patient Management

- Register new patients
- View all patients
- Search patient records
- Update patient details
- Delete patient records

2. Doctor Management

- Add doctors
- View doctor details
- Search doctors

3. Appointment Management

- Book appointments
- View appointments
- Update appointment status
- Search appointments

4. Billing and Payment Management

- Generate bills
- View bills
- Record payments
- View payment history
- Track payment status

Database Design

The project uses MySQL with seven tables:

1. patients
2. doctors
3. appointments
4. prescriptions
5. prescription_items
6. bills
7. payments

Additional database objects:

- Two SQL views
- One stored procedure
- One payment update trigger

Project Structure

HospitalManagement/
│
├── sql/
│   ├── create_database.sql
│   ├── create_tables.sql
│   ├── views.sql
│   ├── procedures.sql
│   └── triggers.sql
│
├── venv/
├── main.py
├── database.py
├── patients.py
├── doctors.py
├── appointments.py
├── billing.py
└── README.md

Installation and Setup

1. Install Python 3.12 and MySQL Server.
2. Clone or download this project.
3. Create and activate a Python virtual environment.
4. Install the required connector:

pip install mysql-connector-python

5. Create the database and tables using the SQL scripts in the "sql" folder.
6. Configure your local MySQL connection in "database.py".
7. Run the application:

python main.py

Future Enhancements

- Graphical user interface
- Doctor and patient login systems
- Prescription management interface
- Appointment reminders
- Detailed hospital analytics and reports

Author

Developed as a Python and MySQL project.