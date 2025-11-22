import json


class DataLoader:
    def __init__(self, db):
        self.db = db

    def load_rooms(self, rooms_file):
        with open(rooms_file, "r", encoding="utf-8") as f:
            rooms = json.load(f)

        params = [(room["id"], room["name"]) for room in rooms]

        self.db.executemany(
            "INSERT IGNORE INTO rooms (id, name) VALUES (%s, %s)",
            params,
        )

    def load_students(self, students_file):
        with open(students_file, "r", encoding="utf-8") as f:
            students = json.load(f)

        params = [
            (s["id"], s["birthday"], s["name"], s["room"], s["sex"])
            for s in students
        ]

        self.db.executemany(
            "INSERT IGNORE INTO students (id, birthday, name, room_id, sex) "
            "VALUES (%s, %s, %s, %s, %s)",
            params,
        )
