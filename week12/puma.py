from mammal import Mammal


class Puma(Mammal):
    def __init__(self, age, tick):
        super().__init__("Puma", age)
        self.tick = tick

        print("A new puma has been created.")

    def speak(self):
        print(f"The {self.Species} purrs and hisses.")