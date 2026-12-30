from functools import reduce

l=[22,4,1,4446,55,39]

def b(a,b):
    if (a>b):
        return a
    return b

c=reduce(b,l)
print(c)