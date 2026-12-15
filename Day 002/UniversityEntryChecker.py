std_age=int(input("Enter Student age: "))
std_id=input("Enter student have id yes or no? ").strip().lower()
print(std_age>=18 and std_id=="yes")