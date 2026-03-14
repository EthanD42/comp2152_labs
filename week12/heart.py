

class Heart:
    def __init__(self, bpm=72):
        self.bpm = bpm

    def beat(self):
        self.bpm = 75
        print("Lub-dub")   


    def __str__(self):
        return f"Heart: {self.bpm} bpm"