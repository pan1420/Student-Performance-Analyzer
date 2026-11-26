
class Student:
    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Student name cannot be empty.")

        self.name = name.strip()
        self.subjects = {}

    def add_subject(self, subject_name):
        subject_name = subject_name.strip()

        if not subject_name:
            raise ValueError("Subject name cannot be empty.")

        if subject_name in self.subjects:
            raise ValueError("Subject already exists.")

        self.subjects[subject_name] = []
        return True

    def add_exam(self, subject_name, exam_name, score, max_score):
        if subject_name not in self.subjects:
            raise ValueError("Subject does not exist.")

        if not exam_name.strip():
            raise ValueError("Exam name cannot be empty.")

        if not isinstance(score, (int, float)) or isinstance(score, bool):
            raise ValueError("Score must be a number.")

        if not isinstance(max_score, (int, float)) or isinstance(max_score, bool):
            raise ValueError("Maximum score must be a number.")

        if max_score <= 0:
            raise ValueError("Maximum score must be greater than zero.")

        if score < 0 or score > max_score:
            raise ValueError("Score must be between 0 and maximum score.")

        exam = {
            "exam_name": exam_name.strip(),
            "score": score,
            "max_score": max_score
        }

        self.subjects[subject_name].append(exam)
        return True

    def remove_subject(self, subject_name):
        if subject_name not in self.subjects:
            raise ValueError("Subject does not exist.")

        del self.subjects[subject_name]
        return True

    def get_subjects(self):
        return list(self.subjects.keys())

    def get_subject_exams(self, subject_name):
        if subject_name not in self.subjects:
            raise ValueError("Subject does not exist.")

        return self.subjects[subject_name]

    def to_dict(self):
        return {
            "name": self.name,
            "subjects": self.subjects
        }

    @classmethod
    def from_dict(cls, data):
        student = cls(data["name"])
        student.subjects = data.get("subjects", {})
        return student
