# class Employee:
#     company="Google"
#     name="Muneeb"

# class TeamLead(Employee):
#     TeamLead="Rafiq"
#     def __init__(self):
#         print(f"In {self.company}, {self.TeamLead} is Team Lead, {self.name} is programmer")

# a=TeamLead()
# print(a)

















class Employee:
    company="Google"
    name="Muneeb"
class Department:
    department="Developement"
class TeamLead(Employee,Department):
    TeamLead="Rafiq"
    def __init__(self):
        print(f"In {self.company}, {self.TeamLead} is Team Lead, {self.name} is programmer")

a=TeamLead()