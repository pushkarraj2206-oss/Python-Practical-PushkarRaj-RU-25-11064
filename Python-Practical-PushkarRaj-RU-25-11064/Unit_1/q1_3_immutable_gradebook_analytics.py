# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 1 | Question: 1.3

SUBJECTS = 4


def read_int(prompt, minimum, maximum=None):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if value < minimum or (maximum is not None and value > maximum):
            limit = f"{minimum}-{maximum}" if maximum is not None else f">= {minimum}"
            print(f"Value must be {limit}.")
            continue
        return value


def letter_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


count = read_int("Enter number of students: ", 1)
collected = []
for index in range(1, count + 1):
    print(f"\n--- Student {index} ---")
    roll_no = read_int("Roll number: ", 1)
    name = input("Name: ").strip()
    marks = tuple(read_int(f"Marks in subject {s} (0-100): ", 0, 100) for s in range(1, SUBJECTS + 1))
    collected.append((roll_no, name, marks))

students = tuple(collected)

results = []
for roll_no, name, (m1, m2, m3, m4) in students:
    total = m1 + m2 + m3 + m4
    percentage = total / SUBJECTS
    grade = letter_grade(percentage)
    passed_all = all(m >= 40 for m in (m1, m2, m3, m4))
    results.append((roll_no, name, (m1, m2, m3, m4), total, percentage, grade, passed_all))
results = tuple(results)

print("\n" + "=" * 78)
print(f"{'Roll':<6}{'Name':<16}{'M1':>5}{'M2':>5}{'M3':>5}{'M4':>5}{'Total':>8}{'Percent':>10}{'Grade':>7}")
print("=" * 78)
for roll_no, name, (m1, m2, m3, m4), total, percentage, grade, _ in results:
    print(f"{roll_no:<6}{name:<16}{m1:>5}{m2:>5}{m3:>5}{m4:>5}{total:>8}{percentage:>9.2f}%{grade:>7}")
print("=" * 78)

topper = max(results, key=lambda r: r[4])
lowest = min(results, key=lambda r: r[4])
subject_averages = tuple(
    sum(record[2][s] for record in results) / len(results) for s in range(SUBJECTS)
)
passing_all = sum(1 for record in results if record[6])
ranked_names = tuple(record[1] for record in sorted(results, key=lambda r: r[4], reverse=True))

print(f"\nClass topper        : {topper[1]} (Roll {topper[0]}) - {topper[4]:.2f}%")
print(f"Lowest scorer       : {lowest[1]} (Roll {lowest[0]}) - {lowest[4]:.2f}%")
print("Subject-wise averages:")
for number, average in enumerate(subject_averages, start=1):
    print(f"  Subject {number}: {average:.2f}")
print(f"Students passing all subjects: {passing_all} of {len(results)}")
print(f"Ranked list (by percentage)  : {ranked_names}")
