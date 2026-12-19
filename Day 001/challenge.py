name =input("Enter Your name: ")
university =input("Enter Your University name: ")
py=int(input("Enter Python scorce: "))
math=int(input("Enter Math scorce: "))
eng=int(input("Enter English scorce: "))
total_marks=300
ob_marks=py+math+eng
percentage=(ob_marks/total_marks)*100

print(f"Name: {name}")
print(f"University : {university}")
print(f"Python  : {py}")
print(f"Math : {math}")
print(f"English : {eng}")

print("======== Result =========")
print(f"Total : {ob_marks} / {total_marks}")
print(f"percentage: {percentage:.2f}")
