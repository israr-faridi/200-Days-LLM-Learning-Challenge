class Employee:
    language="Python"
    department="Promgraming"

    def __init__(self, name, salary):
        self.name =name
        self.salary =salary
        print(f" Name: {self.name}\n Departement: {self.department}\n Language: {self.language}\n Salary: {self.salary}")
    
print("\n Employee no 1")
employee1=Employee("Israr", 1200000)
print("\n Employee no 2")
employee1=Employee("Asim", 1300000)

