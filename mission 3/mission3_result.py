# Python Mission 3: School Result Sheet

num_students = int(input("Enter number of students: "))

while num_students < 0:
    print("Number of students cannot be negative! Try again.")
    num_students = int(input("Enter number of students: "))

if num_students == 0:
    print("No students found.")
else:
    total = 0
    highest = -1
    highest_name = ""
    lowest = 101
    lowest_name = ""
    passed = 0
    failed = 0
    a_plus = 0
    table_rows = ""

    for i in range(1, num_students + 1):
        print(f"\n--- Student {i} ---")
        name = input("Name: ")
        marks = int(input("Marks (0-100): "))

        while marks < 0 or marks > 100:
            print("Invalid marks! Marks must be between 0 and 100.")
            marks = int(input("Enter valid marks (0-100): "))

        if marks >= 80:
            grade = "A+"
            gpa = 5.00
            a_plus += 1
        elif marks >= 70:
            grade = "A"
            gpa = 4.00
        elif marks >= 60:
            grade = "A-"
            gpa = 3.50
        elif marks >= 50:
            grade = "B"
            gpa = 3.00
        elif marks >= 40:
            grade = "C"
            gpa = 2.00
        elif marks >= 33:
            grade = "D"
            gpa = 1.00
        else:
            grade = "F"
            gpa = 0.00

        if marks >= 33:
            passed += 1
        else:
            failed += 1

        total += marks

        if marks > highest:
            highest = marks
            highest_name = name

        if marks < lowest:
            lowest = marks
            lowest_name = name

        table_rows += f"{name:<10} {marks:<8} {grade:<8} {gpa:.2f}\n"

    average = total / num_students

    print("\n======================================")
    print(f"{'Name':<10} {'Marks':<8} {'Grade':<8} {'GPA'}")
    print("--------------------------------------")
    print(table_rows, end="")
    print("======================================")
    print(f"Average Marks: {average:.2f}")
    print(f"Highest Marks: {highest_name} ({highest})")
    print(f"Lowest Marks: {lowest_name} ({lowest})")
    print(f"Passed: {passed}, Failed: {failed}, A+: {a_plus}")
