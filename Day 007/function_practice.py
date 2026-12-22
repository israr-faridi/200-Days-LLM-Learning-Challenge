def calculate_total(price, quantity):
    print(f"Price: {price}")
    print(f"Quantity: {quantity}")
    return price*quantity

total = calculate_total(500,3)
print(f"Total Amount: {total}\n\n\n")




print("========= Default Parameters =========")
def student_details(name, university="BBSUL"):
    print(f"{name} is from {university}")

student_details("Israr")
student_details("Ali")
student_details("Ahmed","NED")





