# STUDENT PERFORMANCE ANALYSIS SYSTEM

# 1. LIST - Student names
students = ["Aditi", "Rohan", "Sana", "Karan", "Priya"]

# 2. TUPLE - Fixed subject names
subjects = ("Maths", "Science", "English")

# 3. DICTIONARY - Student marks
student_marks = {
    "Aditi": {"Maths": 85, "Science": 90, "English": 78},
    "Rohan": {"Maths": 72, "Science": 68, "English": 80},
    "Sana": {"Maths": 95, "Science": 92, "English": 88},
    "Karan": {"Maths": 60, "Science": 75, "English": 65},
    "Priya": {"Maths": 85, "Science": 90, "English": 78}
}

while True:

    print("\n===== STUDENT PERFORMANCE SYSTEM =====")
    print("1. View Students")
    print("2. View Subjects")
    print("3. Display All Marks")
    print("4. Add Student")
    print("5. Update Marks")
    print("6. Performance Analysis")
    print("7. Display Unique Marks")
    print("8. Find Class Topper")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Students:", students)

    elif choice == "2":
        print("Subjects:", subjects)

    elif choice == "3":
        for name, marks in student_marks.items():
            print(name, ":", marks)

    elif choice == "4":
        name = input("Enter student name: ")

        if name not in students:
            marks = {}
            for subject in subjects:
                marks[subject] = int(
                    input(f"Enter {subject} marks: ")
                )

            students.append(name)
            student_marks[name] = marks
            print("Student added successfully!")
        else:
            print("Student already exists!")

    elif choice == "5":
        name = input("Enter student name: ")

        if name in student_marks:
            subject = input("Enter subject: ")

            if subject in subjects:
                new_marks = int(input("Enter new marks: "))

                if 0 <= new_marks <= 100:
                    student_marks[name][subject] = new_marks
                    print("Marks updated!")
                else:
                    print("Marks must be between 0 and 100.")
            else:
                print("Invalid subject!")
        else:
            print("Student not found!")

    elif choice == "6":
        for name, marks in student_marks.items():
            total = sum(marks.values())
            average = total / len(subjects)

            print(name, "- Total:", total,
                  "Average:", round(average, 2))

    elif choice == "7":
        unique_marks = set()

        for marks in student_marks.values():
            unique_marks.update(marks.values())

        print("Unique marks:", sorted(unique_marks))

    elif choice == "8":
        topper = max(
            student_marks,
            key=lambda name: sum(student_marks[name].values())
        )

        print("Class Topper:", topper)
        print("Total Marks:",
              sum(student_marks[topper].values()))

    elif choice == "9":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")