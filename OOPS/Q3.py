class Student:
     def __init__(self, name, marks):
         self.name = name
         self.marks = marks

     def average(self):
        return sum(self.marks) / len(self.marks)

     def grade (self):
        avg = self.average()
        if avg >= 80:
            return 'A'
        elif avg >= 70:
            return 'B'
        elif avg >= 60:
            return 'C'
        else:
            return 'F'

     def report(self):
        print(f"Name: {self.name}, Average Marks: {self.average()}, Grade: {self.grade()}")    


student1 = Student("Alice", [85, 90, 78])
student2 = Student("Bob", [65, 70, 72])

student1.report()
student2.report()
