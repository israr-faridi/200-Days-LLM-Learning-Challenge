class Student:
    university="BBSUl"
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def display_info(self):
        print(f"Name: {self.name} \nAge:{self.age} \nMarks:{self.marks} \nUniversity Name:{self.university}")

student1=Student("Israr",22,85)
student2=Student("Ali",20,90)
print("---------- Student 1 -------------")
student1.display_info()
print("---------- Student 2 -------------")
student2.display_info()