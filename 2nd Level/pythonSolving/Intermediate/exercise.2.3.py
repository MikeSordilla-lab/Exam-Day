# Python Access limiter
"""
There are three access limiter in Python
Public - No underscore before the data member and member function - Can be access within the class, child and outside
Public - _Single underscore before the data member and member function - Can be access within the class, child and outside
Private - __Double underscore before the data member and member function - Can only be access within the class
"""
class Aircraft:

    _weight = 100
    def __fly(self):
        print("The plane is ascending")

    def show(self):
        self.__fly()
class Boeng(Aircraft):

    def land(self):
        print("Plane is landing")

    def total_weight(self):
        print("Plane weight is ", self._weight)
# plane1 = Aircraft()
# plane1.show()

commercial = Boeng()
commercial.total_weight()
print(commercial._weight)