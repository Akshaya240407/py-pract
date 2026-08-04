from abc import ABC, abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
class circle(shape):
    def __init__(self,r):
        self.r=r
    def area(self):
        return 3.14*self.r*self.r
class rectangle(shape):
    def __init__(self,l,w):
        self.l=l
        self.w=w
    def area(self):
        return self.l*self.w
shapes=[circle(5),rectangle(4,6)]
for shape in shapes:
    print(shape.area())
