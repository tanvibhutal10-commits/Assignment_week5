class Animal:
    def sound(self):
        print("Animals make sounds.")


class Dog(Animal):
    def bark(self):
        print("Dog barks: Woof! Woof!")


d = Dog()

d.sound()   
d.bark()    