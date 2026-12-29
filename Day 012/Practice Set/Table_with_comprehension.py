n=int(input("Enter a table number you want: "))

table=[n*i for i in range(1,11)]

for a,item in enumerate(table):
    print(f"{n} X {a+1} = {item}")