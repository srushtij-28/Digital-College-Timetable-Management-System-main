import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

FILES = {
    "departments": DATA_DIR / "departments.json",
    "classrooms": DATA_DIR / "classrooms.json",
    "faculty": DATA_DIR / "faculty.json",
    "subjects": DATA_DIR / "subjects.json",
    "timetable": DATA_DIR / "timetable.json",
}


def initialize_storage():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for file_path in FILES.values():
        if not file_path.exists():
            file_path.write_text("[]", encoding="utf-8")


def load_data(collection):
    if collection not in FILES:
        raise ValueError("Invalid collection.")

    initialize_storage()

    with FILES[collection].open("r", encoding="utf-8") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid JSON in {FILES[collection].name}"
            ) from error

    if not isinstance(data, list):
        raise ValueError("Database file must contain a list.")

    return data


def save_data(collection, data):
    if collection not in FILES:
        raise ValueError("Invalid collection.")

    initialize_storage()

    path = FILES[collection]
    temporary = path.with_suffix(".tmp")

    with temporary.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    temporary.replace(path)
