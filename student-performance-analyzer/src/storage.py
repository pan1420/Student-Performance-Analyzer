
import json
from pathlib import Path
from .student import Student


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "student_data.json"


def save_student(student, file_path=DATA_FILE):
    """Save student data to a JSON file."""

    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(student.to_dict(), file, indent=4, ensure_ascii=False)

    return True


def load_student(file_path=DATA_FILE):
    """Load student data from a JSON file."""

    file_path = Path(file_path)

    if not file_path.exists():
        return None

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return Student.from_dict(data)
