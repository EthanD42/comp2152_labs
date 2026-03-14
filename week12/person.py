from mammal import Mammal

class Person(Mammal):
    def __init__(self, name, age, height):
        super().__init__("Human", age)
        self.name = name
        self.height = height

        print("A new person has been created.")

    def speak(self):
        print(f"{self.name} says: Hello!")

    def __str__(self):
        return f"the Persons name is: {self.name} their Heart Rate is: {self.heart.bpm} bpm"