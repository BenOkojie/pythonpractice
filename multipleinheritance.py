class Animal:
    def eat(self):
        print("animal eating")
class Prey(Animal):
    def flee(self):
        print("This animal is fleeing")
class Predator(Animal):
    def hunt(self):
        print("This animal is hunting")
class Rabbit(Prey):
    pass
class Hawk(Predator):
    pass
class Fish(Prey,Predator):
    pass
rabbit = Rabbit()
fish = Fish()
hawk = Hawk()
fish.hunt()
fish.flee()
try:
    rabbit.hunt()
except Exception as e:
    print(e)
try:
    hawk.flee()
except:
    print("An exception occurred")
hawk.eat()