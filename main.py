from storage import initialize_storage
from timetable_manager import TimetableManager


def line():
    print("-" * 65)


def pause():
    input("\nPress Enter to continue...")


def show_departments(manager):
    if not manager.departments:
        print("No departments registered.")
        return

    line()
    print("DEPARTMENTS")
    line()

    for item in manager.departments:
        print(
            f"{item['id']} | {item['name']} | {item['code']}"
        )


def show_classrooms(manager):
    if not manager.classrooms:
        print("No classrooms registered.")
        return

    line()
    print("CLASSROOMS")
    line()

    for room in manager.classrooms:
        print(
            f"{room['id']} | {room['room_number']} | "
            f"{room['room_type']} | Capacity: {room['capacity']}"
        )


def show_faculty(manager):
    if not manager.faculty:
        print("No faculty registered.")
        return

    line()
    print("FACULTY")
    line()

    for member in manager.faculty:
        department = manager.get_department(
            member["department_id"]
        )

        print(
            f"{member['id']} | {member['name']} | "
            f"{department['name']} | {member['email']}"
        )


def show_subjects(manager):
    if not manager.subjects:
        print("No subjects registered.")
        return

    line()
    print("SUBJECTS")
    line()

    for subject in manager.subjects:
        department = manager.get_department(
            subject["department_id"]
        )

        print(
            f"{subject['id']} | {subject['name']} | "
            f"{subject['code']} | {department['name']}"
        )


def show_timetable(manager, records=None):
    if records is None:
        records = manager.get_timetable()

    if not records:
        print("No timetable entries found.")
        return

    line()
    print("COLLEGE TIMETABLE")
    line()

    for item in records:
        department = manager.get_department(
            item["department_id"]
        )
        subject = manager.get_subject(item["subject_id"])
        faculty = manager.get_faculty(item["faculty_id"])
        classroom = manager.get_classroom(item["classroom_id"])

        print(f"Lecture ID: {item['id']}")
        print(f"Department: {department['name']}")
        print(f"Division: {item['division']}")
        print(f"Semester: {item['semester']}")
        print(f"Subject: {subject['name']}")
        print(f"Faculty: {faculty['name']}")
        print(f"Classroom: {classroom['room_number']}")
        print(f"Day: {item['day']}")
        print(
            f"Time: {item['start_time']} - {item['end_time']}"
        )
        print(f"Type: {item['lecture_type']}")
        line()


def add_department_menu(manager):
    department = manager.add_department(
        input("Department name: "),
        input("Department code: ")
    )

    print(f"Department added: {department['id']}")


def add_classroom_menu(manager):
    room = manager.add_classroom(
        input("Room number: "),
        input("Capacity: "),
        input("Room type (Classroom/Laboratory): ")
    )

    print(f"Classroom added: {room['id']}")


def add_faculty_menu(manager):
    show_departments(manager)

    member = manager.add_faculty(
        input("Faculty name: "),
        input("Email: "),
        input("Department ID: ").strip()
    )

    print(f"Faculty registered: {member['id']}")


def add_subject_menu(manager):
    show_departments(manager)

    subject = manager.add_subject(
        input("Subject name: "),
        input("Subject code: "),
        input("Department ID: ").strip()
    )

    print(f"Subject registered: {subject['id']}")


def add_lecture_menu(manager):
    show_departments(manager)
    show_subjects(manager)
    show_faculty(manager)
    show_classrooms(manager)

    lecture = manager.add_lecture(
        input("Department ID: ").strip(),
        input("Division: "),
        input("Semester: "),
        input("Subject ID: ").strip(),
        input("Faculty ID: ").strip(),
        input("Classroom ID: ").strip(),
        input("Day: "),
        input("Start time (HH:MM): "),
        input("End time (HH:MM): "),
        input("Type (Lecture/Practical): ")
    )

    print(f"Lecture scheduled successfully: {lecture['id']}")


def view_faculty_schedule_menu(manager):
    show_faculty(manager)

    faculty_id = input("Enter faculty ID: ").strip()

    records = manager.get_faculty_schedule(faculty_id)

    show_timetable(manager, records)


def view_division_timetable_menu(manager):
    show_departments(manager)

    department_id = input("Department ID: ").strip()
    division = input("Division: ")

    records = manager.get_timetable(
        department_id=department_id,
        division=division
    )

    show_timetable(manager, records)


def delete_lecture_menu(manager):
    show_timetable(manager)

    lecture_id = input("Lecture ID to delete: ").strip()

    lecture = manager.delete_lecture(lecture_id)

    print(f"Lecture {lecture['id']} deleted successfully.")


def export_menu(manager):
    path = manager.export_timetable()

    print(f"Timetable exported successfully:\n{path}")


def main():
    initialize_storage()
    manager = TimetableManager()

    menu = {
        "1": ("Add Department", lambda: add_department_menu(manager)),
        "2": ("View Departments", lambda: show_departments(manager)),
        "3": ("Add Classroom", lambda: add_classroom_menu(manager)),
        "4": ("View Classrooms", lambda: show_classrooms(manager)),
        "5": ("Register Faculty", lambda: add_faculty_menu(manager)),
        "6": ("View Faculty", lambda: show_faculty(manager)),
        "7": ("Add Subject", lambda: add_subject_menu(manager)),
        "8": ("View Subjects", lambda: show_subjects(manager)),
        "9": ("Schedule Lecture", lambda: add_lecture_menu(manager)),
        "10": ("View Complete Timetable", lambda: show_timetable(manager)),
        "11": ("View Division Timetable", lambda: view_division_timetable_menu(manager)),
        "12": ("View Faculty Schedule", lambda: view_faculty_schedule_menu(manager)),
        "13": ("Delete Lecture", lambda: delete_lecture_menu(manager)),
        "14": ("Export Timetable to CSV", lambda: export_menu(manager))
    }

    while True:
        print("\n")
        line()
        print(" DIGITAL COLLEGE TIMETABLE MANAGEMENT SYSTEM")
        line()

        for number, (label, _) in menu.items():
            print(f"{number}. {label}")

        print("0. Exit")
        line()

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Thank you for using the application.")
            break

        selected = menu.get(choice)

        if selected is None:
            print("Invalid option.")
            pause()
            continue

        try:
            selected[1]()
        except ValueError as error:
            print(f"\nError: {error}")
        except OSError as error:
            print(f"\nFile operation error: {error}")

        pause()


if __name__ == "__main__":
    main()
