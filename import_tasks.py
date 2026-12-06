import csv
from pathlib import Path
from database import init_db, add_task

FILE_PATH = Path(__file__).parent / "data" / "tasks.csv"

init_db()

with open(FILE_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    count = 0

    for row in reader:
        add_task(
            part=row["part"],
            task_number=int(row["task_number"]),
            topic=row["topic"],
            prototype=row["prototype"],
            condition=row["condition"],
            answer=row["answer"],
            solution=row["solution"],
            source=row["source"]
        )

        count += 1

print(f"Успешно загружено заданий: {count}")