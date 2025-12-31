class Engine:
    def __init__(self, hp):
        self.hp = hp
class Wheel:
    def __init__(self, size):
        self.size = size
class Car:
    def __init__(self, eng,whl,colour, make, model):
        self.engine = Engine(eng)                                                     
        self.whl = [Wheel(whl) for i in range(4)]
car = Car("Ford", "Mustang","Red", 500, 18)
