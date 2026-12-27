import csv
from datetime import datetime
from pathlib import Path

from storage import load_data, save_data


DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday"
]


class TimetableManager:

    def __init__(self):
        self.departments = load_data("departments")
        self.classrooms = load_data("classrooms")
        self.faculty = load_data("faculty")
        self.subjects = load_data("subjects")
        self.timetable = load_data("timetable")

    @staticmethod
    def next_id(records, prefix):
        numbers = []

        for record in records:
            record_id = record.get("id", "")

            if record_id.startswith(prefix):
                suffix = record_id[len(prefix):]

                if suffix.isdigit():
                    numbers.append(int(suffix))

        return f"{prefix}{max(numbers, default=0) + 1:04d}"

    @staticmethod
    def validate_text(value, field):
        value = str(value).strip()

        if not value:
            raise ValueError(f"{field} cannot be empty.")

        return value

    @staticmethod
    def validate_time(value, field):
        try:
            return datetime.strptime(value, "%H:%M").time()
        except (ValueError, TypeError):
            raise ValueError(f"{field} must use HH:MM format.")

    @staticmethod
    def find_record(records, record_id, label):
        record = next(
            (item for item in records if item["id"] == record_id),
            None
        )

        if record is None:
            raise ValueError(f"{label} not found.")

        return record

    def save(self, collection):
        data = {
            "departments": self.departments,
            "classrooms": self.classrooms,
            "faculty": self.faculty,
            "subjects": self.subjects,
            "timetable": self.timetable
        }

        save_data(collection, data[collection])

    # ---------------- DEPARTMENT ----------------

    def add_department(self, name, code):
        name = self.validate_text(name, "Department name")
        code = self.validate_text(code, "Department code").upper()

        if any(
            item["code"].lower() == code.lower()
            for item in self.departments
        ):
            raise ValueError("Department code already exists.")

        department = {
            "id": self.next_id(self.departments, "DEP"),
            "name": name,
            "code": code
        }

        self.departments.append(department)
        self.save("departments")

        return department

    def get_department(self, department_id):
        return self.find_record(
            self.departments, department_id, "Department"
        )

    # ---------------- CLASSROOM ----------------

    def add_classroom(self, room_number, capacity, room_type):
        room_number = self.validate_text(
            room_number, "Room number"
        )
        room_type = self.validate_text(room_type, "Room type").title()

        if room_type not in ("Classroom", "Laboratory"):
            raise ValueError(
                "Room type must be Classroom or Laboratory."
            )

        try:
            capacity = int(capacity)
        except (ValueError, TypeError):
            raise ValueError("Capacity must be a whole number.")

        if capacity <= 0:
            raise ValueError("Capacity must be greater than zero.")

        if any(
            room["room_number"].lower() == room_number.lower()
            for room in self.classrooms
        ):
            raise ValueError("Room number already exists.")

        classroom = {
            "id": self.next_id(self.classrooms, "ROOM"),
            "room_number": room_number,
            "capacity": capacity,
            "room_type": room_type,
            "active": True
        }

        self.classrooms.append(classroom)
        self.save("classrooms")

        return classroom

    def get_classroom(self, classroom_id):
        return self.find_record(
            self.classrooms, classroom_id, "Classroom"
        )

    # ---------------- FACULTY ----------------

    def add_faculty(self, name, email, department_id):
        name = self.validate_text(name, "Faculty name")
        email = self.validate_text(email, "Email").lower()

        self.get_department(department_id)

        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Enter a valid email address.")

        if any(
            member["email"] == email for member in self.faculty
        ):
            raise ValueError("Faculty email already exists.")

        member = {
            "id": self.next_id(self.faculty, "FAC"),
            "name": name,
            "email": email,
            "department_id": department_id,
            "active": True
        }

        self.faculty.append(member)
        self.save("faculty")

        return member

    def get_faculty(self, faculty_id):
        return self.find_record(
            self.faculty, faculty_id, "Faculty"
        )

    # ---------------- SUBJECT ----------------

    def add_subject(self, name, code, department_id):
        name = self.validate_text(name, "Subject name")
        code = self.validate_text(code, "Subject code").upper()

        self.get_department(department_id)

        if any(
            subject["code"].lower() == code.lower()
            for subject in self.subjects
        ):
            raise ValueError("Subject code already exists.")

        subject = {
            "id": self.next_id(self.subjects, "SUB"),
            "name": name,
            "code": code,
            "department_id": department_id
        }

        self.subjects.append(subject)
        self.save("subjects")

        return subject

    def get_subject(self, subject_id):
        return self.find_record(
            self.subjects, subject_id, "Subject"
        )

    # ---------------- TIMETABLE ----------------

    def add_lecture(
        self,
        department_id,
        division,
        semester,
        subject_id,
        faculty_id,
        classroom_id,
        day,
        start_time,
        end_time,
        lecture_type
    ):
        department = self.get_department(department_id)
        subject = self.get_subject(subject_id)
        faculty = self.get_faculty(faculty_id)
        classroom = self.get_classroom(classroom_id)

        if subject["department_id"] != department_id:
            raise ValueError(
                "Subject does not belong to this department."
            )

        if faculty["department_id"] != department_id:
            raise ValueError(
                "Faculty does not belong to this department."
            )

        if not faculty["active"] or not classroom["active"]:
            raise ValueError("Faculty or classroom is inactive.")

        division = self.validate_text(division, "Division").upper()
        semester = self.validate_text(semester, "Semester")
        day = self.validate_text(day, "Day").title()
        lecture_type = self.validate_text(
            lecture_type, "Lecture type"
        ).title()

        if day not in DAYS:
            raise ValueError("Invalid day.")

        if lecture_type not in ("Lecture", "Practical"):
            raise ValueError(
                "Lecture type must be Lecture or Practical."
            )

        start = self.validate_time(start_time, "Start time")
        end = self.validate_time(end_time, "End time")

        if end <= start:
            raise ValueError("End time must be after start time.")

        for entry in self.timetable:
            if entry["day"] != day:
                continue

            existing_start = self.validate_time(
                entry["start_time"], "Existing start time"
            )
            existing_end = self.validate_time(
                entry["end_time"], "Existing end time"
            )

            overlap = start < existing_end and end > existing_start

            if not overlap:
                continue

            if entry["faculty_id"] == faculty_id:
                raise ValueError(
                    "Faculty already has a lecture at this time."
                )

            if entry["classroom_id"] == classroom_id:
                raise ValueError(
                    "Classroom is already booked at this time."
                )

            if (
                entry["department_id"] == department_id
                and entry["division"].lower() == division.lower()
                and entry["semester"].lower() == semester.lower()
            ):
                raise ValueError(
                    "This division already has a lecture at this time."
                )

        lecture = {
            "id": self.next_id(self.timetable, "LEC"),
            "department_id": department_id,
            "division": division,
            "semester": semester,
            "subject_id": subject_id,
            "faculty_id": faculty_id,
            "classroom_id": classroom_id,
            "day": day,
            "start_time": start.strftime("%H:%M"),
            "end_time": end.strftime("%H:%M"),
            "lecture_type": lecture_type,
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.timetable.append(lecture)
        self.save("timetable")

        return lecture

    def get_timetable(self, department_id=None, division=None):
        records = self.timetable

        if department_id:
            self.get_department(department_id)
            records = [
                item for item in records
                if item["department_id"] == department_id
            ]

        if division:
            records = [
                item for item in records
                if item["division"].lower() == division.lower()
            ]

        return sorted(
            records,
            key=lambda item: (
                DAYS.index(item["day"]),
                item["start_time"]
            )
        )

    def get_faculty_schedule(self, faculty_id):
        self.get_faculty(faculty_id)

        return sorted(
            [
                item for item in self.timetable
                if item["faculty_id"] == faculty_id
            ],
            key=lambda item: (
                DAYS.index(item["day"]),
                item["start_time"]
            )
        )

    def delete_lecture(self, lecture_id):
        lecture = self.find_record(
            self.timetable, lecture_id, "Lecture"
        )

        self.timetable.remove(lecture)
        self.save("timetable")

        return lecture

    # ---------------- CSV EXPORT ----------------

    def export_timetable(self):
        export_dir = Path(__file__).resolve().parent / "exports"
        export_dir.mkdir(exist_ok=True)

        file_path = export_dir / "college_timetable.csv"

        fields = [
            "lecture_id",
            "department",
            "division",
            "semester",
            "subject",
            "faculty",
            "classroom",
            "day",
            "start_time",
            "end_time",
            "lecture_type"
        ]

        with file_path.open(
            "w", newline="", encoding="utf-8-sig"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for lecture in self.get_timetable():
                department = self.get_department(
                    lecture["department_id"]
                )
                subject = self.get_subject(lecture["subject_id"])
                faculty = self.get_faculty(lecture["faculty_id"])
                classroom = self.get_classroom(
                    lecture["classroom_id"]
                )

                writer.writerow({
                    "lecture_id": lecture["id"],
                    "department": department["name"],
                    "division": lecture["division"],
                    "semester": lecture["semester"],
                    "subject": subject["name"],
                    "faculty": faculty["name"],
                    "classroom": classroom["room_number"],
                    "day": lecture["day"],
                    "start_time": lecture["start_time"],
                    "end_time": lecture["end_time"],
                    "lecture_type": lecture["lecture_type"]
                })

        return file_path
