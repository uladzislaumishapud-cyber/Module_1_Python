from db.database import Database
from services.loader import DataLoader
from services.queries import Queries
from services.exporter import Exporter
import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rooms", required=True)
    parser.add_argument("--students", required=True)
    parser.add_argument("--format", required=True, choices=["json", "xml"])
    args = parser.parse_args()

    db = Database()
    db.connect()

    loader = DataLoader(db)
    loader.load_rooms(args.rooms)
    loader.load_students(args.students)

    queries = Queries(db)
    exporter = Exporter()

    q1 = queries.rooms_with_counts()
    q2 = queries.rooms_smallest_avg_age()
    q3 = queries.rooms_largest_age_diff()
    q4 = queries.rooms_mixed_sex()

    if args.format == "json":
        exporter.save_json(q1, "rooms_counts.json")
        exporter.save_json(q2, "rooms_smallest_avg_age.json")
        exporter.save_json(q3, "rooms_largest_age_diff.json")
        exporter.save_json(q4, "rooms_mixed_sex.json")

    else:
        exporter.save_xml(q1, "rooms_counts.xml")
        exporter.save_xml(q2, "rooms_smallest_avg_age.xml")
        exporter.save_xml(q3, "rooms_largest_age_diff.xml")
        exporter.save_xml(q4, "rooms_mixed_sex.xml")

    print("Файлы сохранены в папку results")


if __name__ == "__main__":
    main()
