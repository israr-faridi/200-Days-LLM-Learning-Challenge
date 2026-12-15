std_name=input("Enter Your Name: ")
std_marks=int(input("Enter Student Marks: "))

if std_marks>=80 and std_marks<=100:
    print(f"Congratulations {std_name}, You get Grade A")
elif std_marks>=60 and std_marks<=79:
    print(f"Congratulations {std_name}, You get Grade B")
elif std_marks>=40 and std_marks<=59:
    print(f"Congratulations {std_name}, You get Grade C")
else:
    print(f"Unfortunately {std_name}, You Fail better try next time.")