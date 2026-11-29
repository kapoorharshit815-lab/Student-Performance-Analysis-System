# STUDENT PERFORMANCE ANALYSIS SYSTEM

students = []

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    marks = []

    print("\nEnter marks out of 100:")
    for i in range(5):
        while True:
            try:
                mark = int(input(f"Subject {i + 1}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    percentage = total / 5
    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)

    print("\nStudent record added successfully!")

def display_students():
    if not students:
        print("\nNo student records available.")
        return

    print("\n========== STUDENT REPORTS ==========")

    for s in students:
        result = "PASS" if all(m >= 40 for m in s["marks"]) else "FAIL"

        print("\nName:", s["name"])
        print("Roll:", s["roll"])
        print("Marks:", s["marks"])
        print("Total:", s["total"], "/ 500")
        print("Percentage:", round(s["percentage"], 2), "%")
        print("Grade:", s["grade"])
        print("Result:", result)

def class_analysis():
    if not students:
        print("\nNo student records available.")
        return

    average = sum(s["percentage"] for s in students) / len(students)
    topper = max(students, key=lambda s: s["percentage"])

    passed = sum(
        1 for s in students
        if all(m >= 40 for m in s["marks"])
    )

    print("\n========== CLASS ANALYSIS ==========")
    print("Total students:", len(students))
    print("Class average:", round(average, 2), "%")
    print("Students passed:", passed)
    print("Students failed:", len(students) - passed)
    print("Topper:", topper["name"])
    print("Topper percentage:", round(topper["percentage"], 2), "%")

def main():
    while True:
        print("\n======================================")
        print(" STUDENT PERFORMANCE ANALYSIS SYSTEM")
        print("======================================")
        print("1. Add Student")
        print("2. Display Student Reports")
        print("3. Class Performance Analysis")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            class_analysis()
        elif choice == "4":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Try again.")

main()