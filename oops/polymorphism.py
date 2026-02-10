class Bird:
    def move(self):
        print("fying")

class Fish:
    def move(self):
        print("swimming")

def travel(animal):
    animal.move()

travel(Bird())
travel(Fish())