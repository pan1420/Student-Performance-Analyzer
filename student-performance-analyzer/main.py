from src.student import Student
from src.storage import save_student, load_student
from src.analytics import analyze_student


def get_number(prompt):
    """Get a valid numeric input from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def display_analytics(student):
    """Display the student's performance analysis."""

    results = analyze_student(student)

    print("\n========== STUDENT ANALYTICS ==========")
    print("Student:", results["student_name"])
    print("Overall Average:", round(results["overall_average"], 2), "%")
    print("Performance:", results["performance"])

    for subject_name, data in results["subjects"].items():
        print(f"\n--- {subject_name} ---")
        print("Exam Count:", data["exam_count"])
        print("Average:", round(data["average"], 2), "%")
        print("Median:", round(data["median"], 2), "%")
        print("Standard Deviation:", round(data["std_deviation"], 2))

        if data["highest"]:
            print("Highest Exam:", data["highest"])
            print("Lowest Exam:", data["lowest"])

        print("25th Percentile:", round(data["percentile_25"], 2))
        print("75th Percentile:", round(data["percentile_75"], 2))

    print("=======================================")


def main():

    print("\nWelcome to Student Performance Analyzer!")

    student = load_student()

    if student is None:
        name = input("Enter student name: ").strip()

        while not name:
            print("Name cannot be empty.")
            name = input("Enter student name: ").strip()

        student = Student(name)

    else:
        print(f"Welcome back, {student.name}!")

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Add Subject")
        print("2. Add Exam")
        print("3. View Analytics")
        print("4. Save Student Data")
        print("5. Exit")
        print("================================")

        choice = input("Enter your choice (1-5): ").strip()

        try:

            if choice == "1":

                subject_name = input("Enter subject name: ").strip()

                student.add_subject(subject_name)
                save_student(student)

                print("Subject added successfully!")

            elif choice == "2":

                if not student.subjects:
                    print("Please add a subject first.")
                    continue

                print("\nAvailable Subjects:")

                for subject in student.get_subjects():
                    print("-", subject)

                subject_name = input("Enter subject name: ").strip()

                exam_name = input("Enter exam name: ").strip()

                score = get_number("Enter score: ")
                max_score = get_number("Enter maximum score: ")

                student.add_exam(
                    subject_name,
                    exam_name,
                    score,
                    max_score
                )

                save_student(student)

                print("Exam added successfully!")

            elif choice == "3":

                display_analytics(student)

            elif choice == "4":

                save_student(student)
                print("Student data saved successfully!")

            elif choice == "5":

                save_student(student)
                print("Data saved. Goodbye!")
                break

            else:

                print("Invalid choice. Please select 1-5.")

        except ValueError as error:

            print("Error:", error)


if __name__ == "__main__":
    main()
