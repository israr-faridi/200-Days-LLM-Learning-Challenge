try:
    a=int(input("Enter First value: "))
    b=int(input("Enter Second value: "))
    print(a/b)
except ZeroDivisionError as n:
    print("Infinite Error")