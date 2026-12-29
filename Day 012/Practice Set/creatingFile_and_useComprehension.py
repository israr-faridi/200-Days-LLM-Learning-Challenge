n=int(input("Table Name: "))

table=[n*i for i in range(1,11)]

with open("Day 012/Practice Set/Table.txt","a") as f:
    for i,item in enumerate(table):
        f.write(f"{n} X {i+1} = {item}\n")
    f.write("\n")