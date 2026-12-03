def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def analyze_student():
    print("===== STUDENT GRADE ANALYZER =====")

    name = input("Enter Student Name: ")

    subjects = ["Tamil", "English", "Python", "Maths", "Computer Science"]
    marks = {}

    for subject in subjects:
        mark = float(input("Enter " + subject + " Marks: "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Enter between 0 and 100.")
            return

        marks[subject] = mark

    total = sum(marks.values())
    average = total / len(subjects)

    grade = calculate_grade(average)

    if all(mark >= 35 for mark in marks.values()):
        result = "PASS"
    else:
        result = "FAIL"

    print("\n===== STUDENT REPORT =====")
    print("Student Name:", name)

    for subject, mark in marks.items():
        print(subject, ":", mark)

    print("Total Marks:", total, "/ 500")
    print("Average:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)

    if average >= 90:
        print("Performance: Excellent")
    elif average >= 75:
        print("Performance: Very Good")
    elif average >= 50:
        print("Performance: Good")
    else:
        print("Performance: Needs Improvement")


analyze_student()