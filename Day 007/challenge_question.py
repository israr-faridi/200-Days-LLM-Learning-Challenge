student_name = "Israr"

subjects = {"Python", "AI", "Math"}

marks = {
    "Python": 85,
    "AI": 90,
    "Math": 75
}

def calculate_total(marks):
    if not marks:
        return "Marks Is Empty"
    return sum(marks.values())
total=calculate_total(marks)

def calculate_average(marks):
    if not marks:
        return "No Marks Available"
    
    value_sum = sum(marks.values())
    values_length=len(marks)
    return value_sum/values_length
average=calculate_average(marks)

def check_result(average):
    if "No Marks Available"==average:
        return "Student marks is empty"
    elif average>=50:
        return "Pass"
    else:
        return "Fail"
result= check_result(average)

print(f"Student name: {student_name}")
print(f"Subjects: {subjects}")
print(f"Total: {total}")
print(f"Average: {average}")
print(f"Result: {result}")