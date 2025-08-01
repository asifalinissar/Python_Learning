

class Organisms:
    
    alive = True
    
class animal(Organisms):
    
    def eat(self):
        print("this animal is eating")
        
class dog (animal):
    
    def bark(self):
        print("this dog is barking")
        
d = dog()

print(d.alive)
d.eat()
d.bark()


