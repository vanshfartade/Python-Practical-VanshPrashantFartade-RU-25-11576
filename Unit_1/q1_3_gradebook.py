# Name: Vansh Prashant Fartade
# Roll Number: RU-25-11576
# Unit: 1
# Question Number: 1.3

PASS_MARK = 40


def read_number(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print(f"Enter a whole number from {low} to {high}.")


def grade(percentage):
    for cutoff, letter in [(80, "A"), (70, "B"), (60, "C"), (40, "D")]:
        if percentage >= cutoff:
            return letter
    return "F"


def read_student(rolls):
    roll = input("Roll number: ").strip()
    while not roll or roll in rolls:
        roll = input("Enter a new, non-empty roll number: ").strip()
    rolls.add(roll)
    name = input("Student name: ").strip()
    while not name:
        name = input("Name is required: ").strip()
    marks = tuple(read_number(f"Subject {i}: ", 0, 100) for i in range(1, 5))
    return roll, name, marks


def main():
    count = read_number("Number of students: ", 1, 10000)
    rolls = set()
    students = tuple(read_student(rolls) for _ in range(count))
    subject_totals = [0] * 4
    passed = 0
    print(f"\n{'Roll':<12}{'Name':<24}{'Total':>7}{'Percent':>10}{'Grade':>8}")
    for roll, name, marks in students:
        total = sum(marks)
        percentage = total / 4
        for i, mark in enumerate(marks):
            subject_totals[i] += mark
        if min(marks) >= PASS_MARK:
            passed += 1
        print(f"{roll:<12}{name:<24}{total:>7}{percentage:>9.2f}%{grade(percentage):>8}")

    ranked = sorted(students, key=lambda student: sum(student[2]) / 4, reverse=True)
    for label, entry in [("Topper", ranked[0]), ("Lowest scorer", ranked[-1])]:
        score = sum(entry[2])
        names = [name for _, name, marks in ranked if sum(marks) == score]
        print(f"{label}: {', '.join(names)} ({score / 4:.2f}%)")
    for i, total in enumerate(subject_totals, start=1):
        print(f"Subject {i} average: {total / count:.2f}")
    print("Passed all four subjects:", passed)
    print("Ranked names:", tuple(name for _, name, _ in ranked))


if __name__ == "__main__":
    main()
