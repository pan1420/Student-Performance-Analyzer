
import numpy as np
from .subject import calculate_percentage


def analyze_subject(exams):
    """Analyze the exam results of one subject using NumPy."""

    if not exams:
        return {
            "exam_count": 0,
            "average": 0,
            "median": 0,
            "std_deviation": 0,
            "highest": None,
            "lowest": None,
            "percentile_25": 0,
            "percentile_75": 0
        }

    percentages = np.array([
        calculate_percentage(exam["score"], exam["max_score"])
        for exam in exams
    ])

    highest_index = np.argmax(percentages)
    lowest_index = np.argmin(percentages)

    return {
        "exam_count": len(percentages),
        "average": float(np.mean(percentages)),
        "median": float(np.median(percentages)),
        "std_deviation": float(np.std(percentages)),
        "highest": {
            "exam_name": exams[highest_index]["exam_name"],
            "percentage": float(percentages[highest_index])
        },
        "lowest": {
            "exam_name": exams[lowest_index]["exam_name"],
            "percentage": float(percentages[lowest_index])
        },
        "percentile_25": float(np.percentile(percentages, 25)),
        "percentile_75": float(np.percentile(percentages, 75))
    }


def analyze_student(student):
    """Analyze all subjects and calculate overall performance."""

    subject_results = {}
    subject_averages = []

    for subject_name, exams in student.subjects.items():
        result = analyze_subject(exams)
        subject_results[subject_name] = result

        if result["exam_count"] > 0:
            subject_averages.append(result["average"])

    if subject_averages:
        overall_average = float(np.mean(subject_averages))
    else:
        overall_average = 0

    if overall_average >= 90:
        performance = "Excellent"
    elif overall_average >= 80:
        performance = "Very Good"
    elif overall_average >= 70:
        performance = "Good"
    elif overall_average >= 50:
        performance = "Pass"
    else:
        performance = "Needs Improvement"

    return {
        "student_name": student.name,
        "overall_average": overall_average,
        "performance": performance,
        "subjects": subject_results,
        "subject_count": len(student.subjects)
    }
