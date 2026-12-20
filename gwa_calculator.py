def calculate_gwa(grades, units):
    total_weighted_grades = 0
    total_units = 0

    for grade, unit in zip(grades, units):
        total_weighted_grades += grade * unit
        total_units += unit

    if total_units == 0:
        return 0

    return total_weighted_grades / total_units


def main():
    subjects = {
        "Chemistry for Engineers": 4,
        "Computer Programming": 2,
        "Civil Welfare Training Service 1": 3,
        "Basic Electronics 1": 2,
        "Understanding the Self": 3,
        "Mathematics in the Modern World": 3,
        "Calculus 1": 3,
        "PATHFIT 1": 2,
        "Engineering Data Analysis": 3
    }

    grades = []
    units = []

    print("===== GWA CALCULATOR =====")

    for subject, unit in subjects.items():
        print(f"\n{subject} ({unit} units)")

        grade = float(input("Enter grade: "))

        grades.append(grade)
        units.append(unit)

    gwa = calculate_gwa(grades, units)

    print("\n========== GWA RESULT ==========")
    print(f"Total Units: {sum(units)}")
    print(f"Your GWA is: {gwa:.2f}")


if __name__ == "__main__":
    main()