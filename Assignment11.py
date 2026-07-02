class Student:
    college_name = "KHC College"

    def __init__(self, student_name):
        self.student_name = student_name

    def display(self):
        print("Student Name:", self.student_name)
        print("College Name:", Student.college_name)
        print("----------------------")


s1 = Student("Tanvi")
s2 = Student("Rudra")
s3 = Student("Amit")
s4 = Student("Priya")
s5 = Student("Rahul")

s1.display()
s2.display()
s3.display()
s4.display()
s5.display()