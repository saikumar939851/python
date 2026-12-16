# 1. Single inheritance: one parent, one child
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

# 2. Multiple inheritance: two parents, one child
class Bird:
    def fly(self):
        print("Flying")

class Fish:
    def swim(self):
        print("Swimming")

class Duck(Bird, Fish):
    def sound(self):
        print("Quack")

# 3. Multilevel inheritance: Animal -> Dog -> Puppy
class Puppy(Dog):
    def play(self):
        print("Playing")

print("--- Single ---")
d = Dog()
d.eat()
d.bark()

print("--- Multiple ---")
duck = Duck()
duck.fly()
duck.swim()
duck.sound()

print("--- Multilevel ---")
p = Puppy()
p.eat()      # from Animal
p.bark()     # from Dog
p.play()     # its own method