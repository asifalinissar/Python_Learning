class Animal:
    alive = True
    
    def eat(self):
        return "this animal is eating"
        
    def sleep(self):
        print("this animal is sleeping")
        
class Rabbit(Animal):
    def run (self):
        print("this rabbit is running")

class Fish(Animal):
    def swim (self):
        print("the fish is swimming")

class Bird(Animal):
    def fly (self):
        print("this bird is flying")

rabbit = Rabbit()
fish = Fish()
bird = Bird()


rabbit.run()
rabbit.sleep()


