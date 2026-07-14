from abc import ABC , abstractmethod

class Animal(ABC):
    @abstractmethod
    def makesound(self):
        pass

class cow(Animal):
    def makesound(self):
        print("bhurr bhurr")

class Lion(Animal):
    def makesound(self):
        print("Roar")

cow1 = cow()
cow1.makesound()

lion1 = Lion()
lion1.makesound()