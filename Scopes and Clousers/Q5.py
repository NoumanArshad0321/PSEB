def class_report(records: list[tuple[str, int | float]]) -> tuple[float, str, list[str]]:
    if not records:
        return (0.0, "", [])

    total_marks = 0
    topper_name = records[0][0]
    highest_marks = records[0][1]
    below_60 = []

    for name, marks in records:
        total_marks += marks

        if marks > highest_marks:
            highest_marks = marks
            topper_name = name

        if marks < 60:
            below_60.append(name)

    average = round(total_marks / len(records), 2)

    return (average, topper_name, below_60)


# Test case
records = [("Ali", 85), ("Sara", 92), ("Ahmed", 58)]
print(class_report(records))  # Output: (78.33, 'Sara', ['Ahmed'])