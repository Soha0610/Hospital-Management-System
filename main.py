class Patient:
    def __init__(self, pid, name, age, disease):
        self.pid = pid
        self.name = name
        self.age = age
        self.disease = disease


class Doctor:
    def __init__(self, did, name, specialization):
        self.did = did
        self.name = name
        self.specialization = specialization


class Inventory:
    def __init__(self, item_id, item_name, quantity):
        self.item_id = item_id
        self.item_name = item_name
        self.quantity = quantity


patients = []
doctors = []
inventory = []
appointments = []


# ---------------- PATIENT ----------------

def add_patient():
    pid = input("Patient ID: ")
    name = input("Name: ")
    age = input("Age: ")
    disease = input("Disease: ")

    patients.append(Patient(pid, name, age, disease))
    print("Patient added successfully.")


def view_patients():
    if not patients:
        print("No patient records.")
        return

    for p in patients:
        print(f"\nID: {p.pid}")
        print(f"Name: {p.name}")
        print(f"Age: {p.age}")
        print(f"Disease: {p.disease}")


# ---------------- DOCTOR ----------------

def add_doctor():
    did = input("Doctor ID: ")
    name = input("Doctor Name: ")
    specialization = input("Specialization: ")

    doctors.append(Doctor(did, name, specialization))
    print("Doctor added successfully.")


def view_doctors():
    if not doctors:
        print("No doctor records.")
        return

    for d in doctors:
        print(f"\nID: {d.did}")
        print(f"Name: {d.name}")
        print(f"Specialization: {d.specialization}")


# ---------------- INVENTORY ----------------

def add_inventory():
    item_id = input("Item ID: ")
    item_name = input("Item Name: ")
    quantity = int(input("Quantity: "))

    inventory.append(Inventory(item_id, item_name, quantity))
    print("Inventory item added.")


def view_inventory():
    if not inventory:
        print("Inventory empty.")
        return

    for item in inventory:
        print(f"\nItem ID: {item.item_id}")
        print(f"Item Name: {item.item_name}")
        print(f"Quantity: {item.quantity}")


def update_inventory():
    item_id = input("Enter Item ID: ")

    for item in inventory:
        if item.item_id == item_id:
            item.quantity = int(input("New Quantity: "))
            print("Stock updated.")
            return

    print("Item not found.")


# ---------------- APPOINTMENT ----------------

def book_appointment():
    patient_name = input("Patient Name: ")
    doctor_name = input("Doctor Name: ")
    date = input("Date (DD/MM/YYYY): ")

    appointments.append({
        "patient": patient_name,
        "doctor": doctor_name,
        "date": date
    })

    print("Appointment booked.")


def view_appointments():
    if not appointments:
        print("No appointments.")
        return

    for a in appointments:
        print("\nPatient:", a["patient"])
        print("Doctor :", a["doctor"])
        print("Date   :", a["date"])


# ---------------- MAIN MENU ----------------

while True:
    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Add Doctor")
    print("4. View Doctors")
    print("5. Add Inventory Item")
    print("6. View Inventory")
    print("7. Update Inventory")
    print("8. Book Appointment")
    print("9. View Appointments")
    print("10. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_patient()

    elif choice == "2":
        view_patients()

    elif choice == "3":
        add_doctor()

    elif choice == "4":
        view_doctors()

    elif choice == "5":
        add_inventory()

    elif choice == "6":
        view_inventory()

    elif choice == "7":
        update_inventory()

    elif choice == "8":
        book_appointment()

    elif choice == "9":
        view_appointments()

    elif choice == "10":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")