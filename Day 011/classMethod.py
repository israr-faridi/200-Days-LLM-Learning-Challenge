class A:
    value=45
    @classmethod
    def checkClass(cl):
        print(f"Class value is {cl.value}")
    
    @property
    def name(self):
        return f"First Name: {self.fname}, Last Name: {self.lname}"
    
    @name.setter
    def name(self,value):
        self.fname=value.split(" ")[0]
        self.lname=value.split(" ")[1]
        

checkValue=A()
checkValue.value=1
checkValue.checkClass()

checkValue.name="Israr Faridi"

print(checkValue.name)

