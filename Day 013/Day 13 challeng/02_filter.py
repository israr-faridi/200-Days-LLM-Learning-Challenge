def divideNum5(n):
    if n%5 ==0:
        return True
    return False
a=[50,666,444,55,8776,5,666,500]

b=list(filter(divideNum5,a))
print(b)