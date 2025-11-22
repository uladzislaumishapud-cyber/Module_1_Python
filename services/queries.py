class Queries:
    def __init__(self, db):
        self.db = db

    # 1. List of rooms and the number of students in each of them
    def rooms_with_counts(self):
        return self.db.run("""
            SELECT rooms.id, rooms.name, COUNT(students.id) AS student_count
            FROM rooms
            LEFT JOIN students ON rooms.id = students.room_id
            GROUP BY rooms.id, rooms.name
            ORDER BY student_count DESC;
        """)

    # 2. 5 rooms with the smallest average age of students
    def rooms_smallest_avg_age(self):
        return self.db.run("""
            SELECT rooms.id, rooms.name, AVG(TIMESTAMPDIFF(YEAR, students.birthday, CURDATE())) AS avg_age
            FROM rooms
            JOIN students ON rooms.id = students.room_id
            GROUP BY rooms.id, rooms.name
            ORDER BY avg_age ASC
            LIMIT 5;
        """)

    # 3. 5 rooms with the largest difference in the age of students
    def rooms_largest_age_diff(self):
        return self.db.run("""
            SELECT rooms.id, rooms.name,
                   MAX(TIMESTAMPDIFF(YEAR, students.birthday, CURDATE())) -
                   MIN(TIMESTAMPDIFF(YEAR, students.birthday, CURDATE())) AS age_diff
            FROM rooms
            JOIN students ON rooms.id = students.room_id
            GROUP BY rooms.id, rooms.name
            ORDER BY age_diff DESC
            LIMIT 5;
        """)

    # 4. List of rooms where different-sex students live
    def rooms_mixed_sex(self):
        return self.db.run("""
            SELECT rooms.id, rooms.name
            FROM rooms
            JOIN students ON rooms.id = students.room_id
            GROUP BY rooms.id, rooms.name
            HAVING COUNT(DISTINCT students.sex) > 1;
        """)
