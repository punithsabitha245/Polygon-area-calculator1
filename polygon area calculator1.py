from abc import ABC, abstractmethod

class Polygon(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Polygon):
    def __init__(self, l, w):
        self.__length = l      
        self.__width = w      

    def area(self):
        return self.__length * self.__width

class Square(Polygon):
    def __init__(self, s):
        self.__side = s       

    def area(self):
        return self.__side * self.__side

# Polymorphism in action:
c = int(input("1.Rectangle 2.Square: "))
if c == 1:
    l, w = map(float, input("Length Width: ").split())
    p = Rectangle(l, w)   
else:
    s = float(input("Side: "))
    p = Square(s)         

print("Area =", p.area())
