# a=int(input("Enter Value you want To divide:"))
# b=int(input("Enter Dividing Value:"))

# if b==0:
#     raise ZeroDivisionError("Hey Your Program is not menth for divide by zero")
# else:
#     print(f"Divide By A/B = {a/b} ")
    
n=input("Write a Essay: ")
if "hack" in n.lower():
    raise Exception("You can not use hack word in our essay")
else:
    print(n)