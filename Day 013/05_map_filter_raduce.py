from functools import reduce


a=[1,2,4,8]
# Reduce 
def sum(a,b):
    return a+b



rudceNumbers= reduce(sum,a)
print("\n======= Reduce =======")
print(rudceNumbers)