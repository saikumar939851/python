class Student:
    def __init__(self, name):       # runs when an object is created
        self.name = name            # store the name in the object

    def greet(self):
        print("Hello", self.name)

s1 = Student("Sai")                 # create an object
s1.greet()