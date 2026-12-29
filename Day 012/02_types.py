from types import List, Tuple, Dict, Union

n:int=5

name:str="Israr"

print(n,name)


def sum(a:int,b:int)->int:
    return a+b

c= sum(4,5)
print(c)



numbers: List[int]=[1,2,3]
person: Tuple[str,int]=("Ali",5)
scorce: Dict[str,int]={"ALi":90,"Hamza":100}

identifier: Union[str,int]="dkk22"
identifier=5

