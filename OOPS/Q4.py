class Student:
    count = 0
    
    def __init__(self):
        Student.count += 1




student1 = Student()
student2 = Student()
student3 = Student()

print("Total number of students:", Student.count)



