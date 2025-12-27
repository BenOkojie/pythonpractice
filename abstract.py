from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
    @abstractmethod
    def move(self):
        pass
    def breathe(self):
        print("breathing fresh air")
class Dog(Animal):
    def speak(self):
        print("bark")
    def move(self):
        print("Dog sprints")
dog = Dog()
dog.speak()
Animal.breathe()
dog.breathe()