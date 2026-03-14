from heart import Heart

class Mammal:
    def __init__(self, Species, age):
        self.Species = Species
        self.age = age
        self.heart = Heart()
        print("A new mammal has been created.")


    def speak(self):
        print(f"The {self.Species} makes a sound.")   


    def __str__(self):
        return f"Mammal: {self.Species}, Age: {self.age}, Heart Rate: {self.heart.bpm} bpm"

a = Mammal("Dog", 5)
print(a)
a.speak()
a.heart.beat()