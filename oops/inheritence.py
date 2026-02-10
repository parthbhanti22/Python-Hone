class Parent:
    def speak(self):
        print("parent spearking")

class Child(Parent):
    def speak(self):
        super().speak()
        print("Chile speaking")

c = Child()
c.speak()