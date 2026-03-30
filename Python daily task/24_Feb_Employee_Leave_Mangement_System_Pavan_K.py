# Employee Leave Management System

employees = {}

# ------------------ Add Employee ------------------
def add_employee():
    emp_id = input("Enter Employee ID: ").upper()

    if emp_id in employees:
        print("Employee ID already exists!")
        return

    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")

    employees[emp_id] = {
        "name": name,
        "department": department,
        "leave_balance": 20,
        "leave_status": None
    }

    print("Employee added successfully!")


# ------------------ Apply Leave ------------------
def apply_leave():
    emp_id = input("Enter Employee ID: ").upper()

    if emp_id not in employees:
        print("Invalid Employee ID!")
        return

    try:
        days = int(input("Enter number of leave days: "))
    except ValueError:
        print("Please enter valid numeric leave days!")
        return

    if days <= 0:
        print("Leave days must be greater than 0")
        return

    if days > employees[emp_id]["leave_balance"]:
        print("Insufficient leave balance!")
        return

    employees[emp_id]["leave_status"] = {
        "days": days,
        "status": "Pending"
    }

    print("Leave applied successfully! Status: Pending")


# ------------------ Approve / Reject Leave ------------------
def approve_reject_leave():
    emp_id = input("Enter Employee ID: ").upper()

    if emp_id not in employees:
        print("Invalid Employee ID!")
        return

    leave_info = employees[emp_id]["leave_status"]

    if not leave_info or leave_info["status"] != "Pending":
        print("No pending leave request for this employee!")
        return

    print("1. Approve Leave")
    print("2. Reject Leave")
    choice = input("Enter choice: ")

    if choice == "1":
        employees[emp_id]["leave_balance"] -= leave_info["days"]
        employees[emp_id]["leave_status"]["status"] = "Approved"
        print("Leave Approved!")
    elif choice == "2":
        employees[emp_id]["leave_status"]["status"] = "Rejected"
        print("Leave Rejected!")
    else:
        print("Invalid choice!")


# ------------------ Show Leave Balance ------------------
def show_leave_balance():
    emp_id = input("Enter Employee ID: ").upper()

    if emp_id not in employees:
        print("Invalid Employee ID!")
        return

    emp = employees[emp_id]

    print("\nEmployee Name:", emp["name"])
    print("Department:", emp["department"])
    print("Remaining Leave Balance:", emp["leave_balance"])
    print("Leave Status:", emp["leave_status"])


# ------------------ View All Employees ------------------
def view_all_employees():
    if not employees:
        print("No employees found!")
        return

    for emp_id, emp in employees.items():
        print("\nEmployee ID:", emp_id)
        print("Name:", emp["name"])
        print("Department:", emp["department"])
        print("Leave Balance:", emp["leave_balance"])
        print("Leave Status:", emp["leave_status"])


# ------------------ Main Menu ------------------
def main_menu():
    while True:
        print("\n--- Employee Leave Management System ---")
        print("1. Add Employee")
        print("2. Apply Leave")
        print("3. Approve/Reject Leave")
        print("4. Show Leave Balance")
        print("5. View All Employees")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            apply_leave()
        elif choice == "3":
            approve_reject_leave()
        elif choice == "4":
            show_leave_balance()
        elif choice == "5":
            view_all_employees()
        elif choice == "6":
            print("Exiting system... Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1-6")


# Run Program
main_menu()