
from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak():
        pass

class Lion(Animal):
    def __init__(self, name):
        self.name=name
    def speak(self):
        print(f"{self.name} the Lion Roars")

class Dog(Animal):
     def __init__(self, name):
        self.name=name
     def speak(self):
        print(f"{self.name} the dog Barks")

    
class Cat(Animal):
    def __init__(self, name):
        self.name=name
    def speak(self):
        print(f"{self.name} the cat Meows")
pets = [Cat("chester"), Dog("Clifford"), Lion("Momo")]
for pet in pets:
    pet.speak()

    