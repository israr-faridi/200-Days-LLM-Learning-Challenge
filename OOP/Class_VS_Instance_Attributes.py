class Student:
    university="BBSUL"
    def __init__(self, name, age):
        self.name=name
        self.age=age

student1=Student("Israr",22)
student2=Student("Ali",20)

print("============== Student1 ===============")
print(f"Student 1 Name: {student1.name}, age is: {student1.age} and university Name is: {student1.university}")

print("============== Student2 ===============")
print(f"Student 2 Name: {student2.name}, age is: {student2.age} and university Name is: {student2.university}")