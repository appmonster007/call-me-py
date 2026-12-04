class Animal:
    def speak(self): pass

class Dog(Animal):
    def speak(self): pass

class Cat(Animal):
    pass

class Ghost(Animal):
    def speak(self): pass

class Robot:
    def speak(self): pass

def talk(a):
    a.speak()

talk(Dog())
talk(Cat())
r = Robot()
