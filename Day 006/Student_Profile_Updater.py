student = {
    "name": "Israr",
    "age": 22,
    "course": "Computer Science",
    "city": "Karachi"
}
print("============= Student Profile Updater =============")
print(f"Original: {student}")
student["email"]="israr@example.com"
student["age"]=23
del student["city"]
removeCourse=student.pop("course")

print(f"Removed Course: {removeCourse}")
print(f"Updated: {student}")
print(f"Total Fields: {len(student.keys())}")