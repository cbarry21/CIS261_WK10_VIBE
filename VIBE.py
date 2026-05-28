# Roy C. Barry
# CIS261
# WK10 VIBE Coding

import os
import sys

STUDENT_FILE = "student_grades.txt"

# Option A chosen: use a list of dictionaries for student records.
# Each record has keys: 'name', 'id', 'test1', 'test2', 'test3', 'average', 'grade'.

def load_records():
    students = []
    if not os.path.exists(STUDENT_FILE):
        return students

    try:
        with open(STUDENT_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Warning: skipping invalid line {line_number} in {STUDENT_FILE}.")
                    continue
                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    student = {
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    }
                    students.append(student)
                except ValueError:
                    print(f"Warning: invalid score values on line {line_number} in {STUDENT_FILE}.")
    except IOError as err:
        print(f"Error loading student records: {err}")
    return students


def save_records(students):
    try:
        with open(STUDENT_FILE, "w", encoding="utf-8") as file:
            for student in students:
                line = (
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}"
                )
                file.write(line + "\n")
        print(f"Student records saved to {STUDENT_FILE}.")
    except IOError as err:
        print(f"Error saving student records: {err}")


def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3.0


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def get_input(prompt):
    user_input = input(prompt).strip()
    if user_input.upper() == "ESC":
        print("Exiting program...")
        sys.exit(0)
    return user_input


def get_float(prompt):
    while True:
        value = get_input(prompt)
        try:
            return float(value)
        except ValueError:
            print("Invalid number. Please enter a valid floating-point score or ESC to exit.")


def add_student(students):
    print("\nAdd New Student Record")
    name = get_input("Enter student name (or ESC to exit): ")
    student_id = get_input("Enter student ID: ")
    test1 = get_float("Enter Test 1 score: ")
    test2 = get_float("Enter Test 2 score: ")
    test3 = get_float("Enter Test 3 score: ")
    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }
    students.append(student)
    print(f"Added {name} with average {average:.2f} and grade {grade}.")
    save_records(students)


def display_students(students):
    print("\nStudent Records")
    if not students:
        print("No student records available.")
        return
    header = (
        f"{'Name':<20} {'ID':<12} {'Test1':>6} {'Test2':>6} {'Test3':>6} "
        f"{'Average':>8} {'Grade':>6}"
    )
    print(header)
    print("-" * len(header))
    for student in students:
        print(
            f"{student['name']:<20} {student['id']:<12} "
            f"{student['test1']:.2f} {student['test2']:.2f} {student['test3']:.2f} "
            f"{student['average']:.2f} {student['grade']:>6}"
        )


def display_statistics(students):
    print("\nClass Statistics")
    if not students:
        print("No student records available for statistics.")
        return
    averages = [student["average"] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Class average:   {class_average:.2f}")


def search_student(students):
    query = get_input("Enter student name to search (case-insensitive): ")
    query_lower = query.lower()
    matches = [s for s in students if query_lower in s["name"].lower()]
    if not matches:
        print(f"No students found with name matching '{query}'.")
        return
    print(f"Found {len(matches)} student(s):")
    for student in matches:
        print(
            f"Name: {student['name']}, ID: {student['id']}, "
            f"Average: {student['average']:.2f}, Grade: {student['grade']}"
        )


def main():
    students = load_records()
    print("Student Grade Calculator")
    print("Type ESC at any prompt to exit the program.")

    while True:
        print("\nMenu")
        print("1 - Add new student record")
        print("2 - Display all students")
        print("3 - Display class statistics")
        print("4 - Search student by name")
        print("5 - Save records")
        print("ESC - Exit")

        choice = input("Choose an option: ").strip()
        if choice.upper() == "ESC":
            save_records(students)
            print("Goodbye!")
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            save_records(students)
        else:
            print("Invalid selection. Please choose a valid option or ESC to exit.")


if __name__ == "__main__":
    main()

