
def calculate_percentage(score, max_score):
    """Calculate an exam score as a percentage."""
    if max_score <= 0:
        raise ValueError("Maximum score must be greater than zero.")

    if score < 0 or score > max_score:
        raise ValueError("Invalid exam score.")

    return (score / max_score) * 100


def get_exam_details(exam):
    """Return exam details including its percentage."""
    percentage = calculate_percentage(
        exam["score"],
        exam["max_score"]
    )

    return {
        "exam_name": exam["exam_name"],
        "score": exam["score"],
        "max_score": exam["max_score"],
        "percentage": percentage
    }
