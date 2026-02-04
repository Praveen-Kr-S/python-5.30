#Operator overloading
'''
a = 30
b = 20
c = "Praveen"
d = " Kumar"
#print(a+b)
#print(c+d)
#print(a+c)
print(a.__add__(b))
print(a.__sub__(b))
print(a.__add__(c))
print(a.__sub__(d))
'''
#abstraction

from abc import ABC,abstractmethod

class upi(ABC):
    @abstractmethod
    def pay(self):
        print("Full Source Code...")

class gpay(upi):
    def pay(self):
        print("Gpay payment system ON...")

class phonepe(upi):
    def pay(self):
        print("phonepe payment system ON...")
#g = gpay()
#g.pay()

#p = phonepe()
#p.pay()


    
#Encapsulation
"""
private = __
protected = _
public
"""

class ac_data:
    Name = "Kamalesh"
    _acNo = "7654321"
    __pin = None
    def data(self,d):
        self.__pin = d
        #print(self.__pin)

class gpay(ac_data):
    def show(self):
        print(self.Name)
        #print(self.__pin)

ac = ac_data()
#print(ac.Name)
#print(ac.__pin)
g = gpay()
g.show()
g.data(8899)
#print(ac._acNo)




        
    
















