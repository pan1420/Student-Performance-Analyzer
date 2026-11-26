import pytest
from src.student import Student
from src.analytics import analyze_subject, analyze_student


def test_analyze_subject():
    exams = [
        {"exam_name": "Midterm", "score": 80, "max_score": 100},
        {"exam_name": "Final", "score": 90, "max_score": 100}
    ]

    result = analyze_subject(exams)

    assert result["exam_count"] == 2
    assert result["average"] == 85
    assert result["median"] == 85
    assert result["highest"]["exam_name"] == "Final"
    assert result["lowest"]["exam_name"] == "Midterm"


def test_analyze_empty_subject():
    result = analyze_subject([])

    assert result["exam_count"] == 0
    assert result["average"] == 0
    assert result["highest"] is None
    assert result["lowest"] is None


def test_analyze_student():
    student = Student("Liam")

    student.add_subject("Math")
    student.add_exam("Math", "Midterm", 80, 100)
    student.add_exam("Math", "Final", 90, 100)

    student.add_subject("Physics")
    student.add_exam("Physics", "Midterm", 70, 100)

    result = analyze_student(student)

    assert result["student_name"] == "Liam"
    assert result["overall_average"] == 77.5
    assert result["performance"] == "Good"
    assert result["subject_count"] == 2


def test_student_without_exams():
    student = Student("Liam")
    student.add_subject("Math")

    result = analyze_student(student)

    assert result["overall_average"] == 0
    assert result["performance"] == "Needs Improvement"
