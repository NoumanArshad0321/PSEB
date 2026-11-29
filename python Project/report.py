# students=int(input("How many students? "))

# if students > 0 and students<=100:
#     def get_marks():
  
#      for i in students:
     
#       student_name = input("Enter the name of student ")
#       english = int(input("English marks: "))
#       math = int(input("Math marks : "))



# else:
#    print("invalid input.")


SUBJECTS = ("English", "Maths", "Computer")

students = []

def get_marks(subject):
    while True:
        marks = int(input(subject + " marks: "))

        if marks >= 0 and marks <= 100:
            return marks
        else:
            print("Invalid marks, try again")


def calculate_result(marks):
    total = sum(marks)
    percentage = round(total / 3, 2)

    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    return total, percentage, grade


def print_report(name, marks):
    total, percentage, grade = calculate_result(marks)

    print("\n------ Report Card ------")
    print("Name:", name)

    for i in range(len(SUBJECTS)):
        print(SUBJECTS[i], marks[i])

    if grade == "F":
        result = "Fail"
    else:
        result = "Pass"

    print("Total:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
    print("Result:", result)


def find_topper(students):
    topper_name = ""
    topper_percentage = 0

    for student in students:
        name = student[0]
        marks = student[1]

        total, percentage, grade = calculate_result(marks)

        if percentage > topper_percentage:
            topper_name = name
            topper_percentage = percentage

    return topper_name, topper_percentage


# Main program

number = int(input("How many students? "))

for i in range(number):
    print("\nStudent", i + 1)

    name = input("Student name: ").title()

    marks = []

    for subject in SUBJECTS:
        mark = get_marks(subject)
        marks.append(mark)

    students.append((name, tuple(marks)))


# Print report cards
for student in students:
    print_report(student[0], student[1])


# Find topper
name, percentage = find_topper(students)

print("\nTopper:", name, "(" + str(percentage) + "%)")


total_percentage = 0

for student in students:
    total, percentage, grade = calculate_result(student[1])
    total_percentage = total_percentage + percentage

average = total_percentage / number

print("Class average:", round(average, 2), "%")