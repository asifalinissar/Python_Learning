
from abc import ABC, abstractmethod

class Vehicle(ABC):
    
    @abstractmethod
    def go (self):
        pass
    
class Car(Vehicle):
    def go (self):
        print("the car is driving")
        
        
class MotorCycle(Vehicle):
    def go (self):
        print("the motorcycle is driving")

car = Car()
motorcycle = MotorCycle()

car.go()
motorcycle.go()