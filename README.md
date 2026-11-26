# Student Performance Analyzer

A Python-based application that helps students track their academic performance and analyze exam results using **NumPy**.

The application allows users to manage subjects and exams, calculate performance statistics, and save student records in a JSON file.

## Features

- **Student Management:** Create and manage student records.
- **Subject Management:** Add subjects to a student's record.
- **Exam Management:** Add exams with scores and maximum possible marks.
- **Performance Analytics:** Calculate:
  - Average
  - Median
  - Standard Deviation
  - Highest and Lowest Exam Scores
  - 25th and 75th Percentiles
- **Performance Classification:** Classify overall performance as Excellent, Very Good, Good, Pass, or Needs Improvement.
- **Data Persistence:** Save and load student records using JSON.
- **Input Validation:** Handle invalid inputs and prevent incorrect exam scores.

## Technologies Used

- Python
- NumPy
- JSON
- Pytest

## Project Structure

```text
student-performance-analyzer/
│
├── data/
│   └── student_data.json
│
├── src/
│   ├── __init__.py
│   ├── student.py
│   ├── subject.py
│   ├── analytics.py
│   └── storage.py
│
├── tests/
│   └── test_analytics.py
│
├── main.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/student-performance-analyzer.git
cd student-performance-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```powershell
.venv\Scripts\Activate
```

### 4. Install dependencies

```bash
pip install numpy pytest
```

## How to Run

Run the application from the project root directory:

```bash
python main.py
```

Follow the interactive menu to add subjects, record exam scores, and view performance analytics.

## Running Tests

Run the automated tests using:

```bash
python -m pytest -v
```

## Example Analytics

For a student with the following exam results:

| Exam | Score | Maximum Score |
|---|---:|---:|
| Midterm | 80 | 100 |
| Final | 90 | 100 |

The analyzer calculates:

- Average: 85%
- Median: 85%
- Highest Exam: Final
- Lowest Exam: Midterm

## Learning Objectives

This project demonstrates practical use of:

- Object-Oriented Programming (OOP)
- Python modules and packages
- Data validation and exception handling
- NumPy for statistical calculations
- JSON file handling
- Unit testing with Pytest

## Author

**Your Name**

