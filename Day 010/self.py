class Employee:
    name="Israr"
    salary=1200000
    def getInfo(self):
        print(f"Hey {self.name}, how are you? I know your salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good Morning.")


employee1=Employee()
employee1.greet()
employee1.getInfo()