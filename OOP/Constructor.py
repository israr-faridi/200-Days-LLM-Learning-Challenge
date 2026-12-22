class Student:
    def __init__(self, name, age):
        self.name=name
        self.age=age
        
student1=Student("Israr",22)
student2=Student("Ali",20)
print("====== Student1 =======")
print(f"Student1 Name: {student1.name}, and age is: {student1.age}")
print("====== Student2 =======")
print(f"Student1 Name: {student2.name}, and age is: {student2.age}")