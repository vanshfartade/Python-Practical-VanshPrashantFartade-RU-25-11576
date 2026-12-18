# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
import re

FOLDER = Path(__file__).resolve().parent
SERVER = FOLDER / "server.log"


def generate_log():
    start = datetime(2026, 12, 1, 9, 0)
    events = [
        ("INFO", "Server started successfully"),
        ("INFO", "User login successful"),
        ("INFO", "Report request received"),
        ("WARNING", "Slow database response"),
        ("INFO", "Report request completed"),
        ("ERROR", "Database connection failed"),
        ("WARNING", "Retrying database connection"),
        ("INFO", "Database connection restored"),
        ("INFO", "User session closed"),
        ("ERROR", "Report request timed out"),
        ("WARNING", "Server memory usage high"),
        ("INFO", "Server cache cleared"),
    ]
    with SERVER.open("w", encoding="utf-8", newline="\n") as log:
        for i in range(24):
            level, message = events[i % len(events)]
            stamp = start + timedelta(minutes=5 * i)
            log.write(f"{stamp} {level} {message}\n")


def main():
    if not SERVER.exists():
        generate_log()
    with SERVER.open("r", encoding="utf-8") as log:
        lines = log.readlines()
    levels = Counter()
    words = Counter()
    for line in lines:
        fields = line.split(maxsplit=3)
        if len(fields) == 4:
            levels[fields[2]] += 1
            words.update(re.findall(r"[a-z]+", fields[3].lower()))

    with (FOLDER / "report.txt").open("w", encoding="utf-8") as report:
        print("SERVER LOG SUMMARY", file=report)
        print("Lines:", len(lines), file=report)
        print("Words:", sum(len(line.split()) for line in lines), file=report)
        print("Characters:", sum(len(line) for line in lines), file=report)
        print("\nEvents by severity", file=report)
        for level in ("INFO", "WARNING", "ERROR"):
            print(f"{level:<12}{levels[level]:>3}", file=report)
        print("\nTop five words in messages", file=report)
        for word, count in words.most_common(5):
            print(f"{word:<14}{count:>3}", file=report)

    with (FOLDER / "audit.txt").open("a", encoding="utf-8") as audit:
        stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        print(f"{stamp} | Analyzed {len(lines)} lines | Saved report.txt", file=audit)
    print("Report saved to report.txt and execution recorded in audit.txt.")


if __name__ == "__main__":
    main()
