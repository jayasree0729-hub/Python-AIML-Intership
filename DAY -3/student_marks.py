import csv
from pathlib import Path


def print_student_summary(csv_path: str) -> None:
    path = Path(csv_path)
    try:
        with open(path, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            scores: list[float] = []
            count = 0
            for row in reader:
                count += 1
                scores.append(float(row["score"]))
    except FileNotFoundError:
        print(f"CSV file not found: {path}")
        return
    except (KeyError, ValueError) as exc:
        print(f"Invalid CSV data in {path}: {exc}")
        return
    finally:
        pass

    if count == 0:
        print("No student records found.")
        return

    average = sum(scores) / count
    print(f"Total Students: {count}")
    print(f"Average Score: {average:.2f}")
    print(f"Highest Score: {max(scores):.2f}")