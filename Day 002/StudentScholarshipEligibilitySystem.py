std_name=input("Enter Student Name: ")
std_marks=int(input("Enter Student Marks: "))
std_attendance=int(input("Enter Student Attendance: "))

if std_marks<0 or std_marks>100:
    print("Invalid Marks")
elif std_attendance<0 or std_attendance>100:
    print("Invalid Attendance")
elif std_marks>=80 and std_attendance>=75:
    print(f"Congratulations {std_name}, you are eligible")
elif std_marks>=60 and std_attendance>=75:
    print(f"Ohh {std_name}, Your marks is less, you is in waiting list.")
else:
    print(f"Unfortunty {std_name}, You are not selected. Try next time.")