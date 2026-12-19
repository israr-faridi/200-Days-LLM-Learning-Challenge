student = {
    "name": "Israr",
    "age": 22,
    "course": "Computer Science",
    "university": "BBSUL"
}
print(f"Student Name: {student.get('name')}")
print(f"Email: {student.get('email','Not Provided')}")
print(f"Keys: {student.keys()}")
print(f"Values: {student.values()}")
print(f"Items: {student.items()}")
student.pop("name")