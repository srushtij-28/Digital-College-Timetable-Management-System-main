# Digital College Timetable Management System

## Project Overview

The Digital College Timetable Management System is a Python-based
application designed to simplify the scheduling and management
of college lectures and practical sessions.

It allows administrators to register departments, classrooms,
faculty members, and subjects and create weekly timetables.

The system checks scheduling conflicts before saving a lecture.

## Technologies Used

- Python
- JSON
- CSV
- Object-Oriented Programming
- File Handling
- Date and Time Validation

## Features

1. Department Management
2. Classroom Management
3. Faculty Registration
4. Subject Management
5. Lecture Scheduling
6. Practical Session Scheduling
7. Faculty Conflict Detection
8. Classroom Conflict Detection
9. Division Conflict Detection
10. Faculty Schedule Viewing
11. Division Timetable Viewing
12. Lecture Deletion
13. CSV Timetable Export

## Project Structure

College_Timetable_Management/
- data/
  - departments.json
  - classrooms.json
  - faculty.json
  - subjects.json
  - timetable.json
- exports/
  - .gitkeep
- storage.py
- timetable_manager.py
- main.py
- requirements.txt
- .gitignore
- README.md

## Installation

### Step 1: Install Python

Install Python 3.10 or above.

### Step 2: Clone the repository

git clone YOUR_REPOSITORY_URL

### Step 3: Open the project folder

cd Day328_College_Timetable_Management

### Step 4: Create a virtual environment (optional)

python -m venv venv

Activate on Windows:

venv\Scripts\activate

Activate on Linux/Mac:

source venv/bin/activate

### Step 5: Run the application

python main.py

No external dependencies are required.

## Application Workflow

1. Register a department.
2. Register classrooms.
3. Register faculty members.
4. Add department subjects.
5. Schedule lectures and practical sessions.
6. View the complete college timetable.
7. View individual faculty schedules.
8. View division timetables.
9. Delete unwanted lecture entries.
10. Export the timetable to CSV.

## Example

Department:
- Name: Computer Engineering
- Code: COMP

Faculty:
- Name: Rahul Patil

Subject:
- Name: Python Programming
- Code: PY101

Classroom:
- Room: C101
- Capacity: 40

Lecture:
- Division: A
- Semester: 1
- Day: Monday
- Start Time: 09:00
- End Time: 10:00
- Type: Lecture

The system checks faculty, classroom, and division availability
before adding the lecture.

## Data Storage

All application data is stored in JSON files.

Timetable exports are saved as CSV files in the exports folder.

Local records are excluded from Git.

## Future Improvements

- Django web application interface
- MySQL database integration
- Faculty login
- Student timetable portal
- Automatic timetable generation
- Lecture cancellation and rescheduling
- Holiday management
- PDF timetable generation
- Mobile-friendly interface
- Email notifications

## Learning Outcomes

- Python OOP
- CRUD operations
- JSON file handling
- Data validation
- List and dictionary operations
- Scheduling conflict detection
- CSV file generation
- Modular Python development

