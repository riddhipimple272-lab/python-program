
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display_details(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
    


s1 = Student("Siddhi", 101, 85)
s2 = Student("Priya", 102, 90)
s3 = Student("Sneha", 103, 80)

s1.display_details()
s2.display_details()
s3.display_details()
