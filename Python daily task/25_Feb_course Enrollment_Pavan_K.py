# -----------------------------
# Course Enrollment System
# -----------------------------

students = {}                # dictionary created for stud & courses
courses = {}


# -----------------------------
# MODULE 1: Add Student
# -----------------------------
def add_student():                          # Function create
    student_id = input("Enter Student ID: ").strip()       # .strip = remove spaces from starting & Ending

    if student_id in students:
        print("❌ Error: Student ID already exists.")
        return

    name = input("Enter Student Name: ").strip()
    email = input("Enter Email: ").strip()

    if "@" not in email:
        print("❌ Error: Invalid email format.")
        return

    students[student_id] = {
        "name": name,
        "email": email,
        "courses": []
    }

    print("✅ Student added successfully!")


# -----------------------------
# MODULE 2: Add Course
# -----------------------------
def add_course():               # function created for courses
    course_id = input("Enter Course ID: ").strip()

    if course_id in courses:
        print("❌ Error: Course ID already exists.")
        return

    name = input("Enter Course Name: ").strip()

    try:
        duration = int(input("Enter Course Duration (months): "))     #duration converted into integer
        fee = float(input("Enter Course Fee: "))                      #fee converted float
    except ValueError:
        print("❌ Error: Duration and Fee must be numeric.")
        return

    courses[course_id] = {
        "name": name,
        "duration": duration,
        "fee": fee
    }                                                               # course added into dictionary

    print("✅ Course added successfully!")


# -----------------------------
# MODULE 3: Enroll Student
# -----------------------------
def enroll_student():                                        # function created for enroll student
    student_id = input("Enter Student ID: ").strip()
    course_id = input("Enter Course ID: ").strip()

    if student_id not in students:
        print("❌ Error: Student not found.")
        return

    if course_id not in courses:
        print("❌ Error: Course not found.")
        return

    if course_id in students[student_id]["courses"]:
        print("❌ Error: Student already enrolled in this course.")
        return

    students[student_id]["courses"].append(course_id)
    print("✅ Student enrolled successfully!")


# -----------------------------
# MODULE 4: View Student Details
# -----------------------------
def view_student_details():
    student_id = input("Enter Student ID: ").strip()

    if student_id not in students:
        print("❌ Error: Student not found.")
        return

    student = students[student_id]                #collect the info of student
    total_fee = 0                                  #put value 0 then add

    print("\n----- Student Details -----")
    print(f"Name  : {student['name']}")
    print(f"Email : {student['email']}")
    print("Enrolled Courses:")

    if not student["courses"]:
        print("  No courses enrolled.")
    else:
        for course_id in student["courses"]:            #use loop when student in courses there
            course = courses[course_id]
            print(f"  {course['name']} - Fee: {course['fee']}")
            total_fee += course["fee"]                   # every course fee will be added

    print(f"Total Fee: {total_fee}")
    print("----------------------------")


# -----------------------------
# MODULE 5: Summary Report
# -----------------------------
def summary_report():
    total_students = len(students)
    total_courses = len(courses)

    enrollment_count = {}
    total_revenue = 0

    for student in students.values():
        for course_id in student["courses"]:
            enrollment_count[course_id] = enrollment_count.get(course_id, 0) + 1           #how many times course enroll we measured
            total_revenue += courses[course_id]["fee"]

    most_enrolled_course = None
    max_count = 0

    for course_id, count in enrollment_count.items():
        if count > max_count:
            max_count = count
            most_enrolled_course = courses[course_id]["name"]

    print("\n----- Summary Report -----")
    print(f"Total Students: {total_students}")
    print(f"Total Courses : {total_courses}")

    if most_enrolled_course:
        print(f"Most Enrolled Course: {most_enrolled_course} ({max_count} enrollments)")
    else:
        print("Most Enrolled Course: None")

    print(f"Total Revenue Generated: {total_revenue}")
    print("----------------------------")


# -----------------------------
# MAIN MENU LOOP
# -----------------------------
def main():
    while True:
        print("\nCOURSE ENROLLMENT SYSTEM")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student")
        print("4. View Student Details")
        print("5. View Summary Report")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            add_course()
        elif choice == "3":
            enroll_student()
        elif choice == "4":
            view_student_details()
        elif choice == "5":
            summary_report()
        elif choice == "6":
            print("✅ Exiting system. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select from 1 to 6.")


# Run the program
main()