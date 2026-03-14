from mammal  import Mammal
from person import Person
from puma import Puma
from tick import Tick


Hippo = Mammal("Hippo", 8)
Hippo.speak()

Bob = Person("Bob", 35, 180)
Bob.heart.beat()


Tick1 = Tick(Hippo)
Tick1.suck_blood()



Tick2 = Tick(None)
Puma1 = Puma(6, Tick2)
print(Puma1)
Puma1.speak() 
Puma1.tick.host = Puma1
Puma1.tick.suck_blood()


print(f"Puma has a heart rate of {Puma1.heart.bpm} bpm.")
print(f"Bob has a heart rate of {Bob.heart.bpm} bpm.")
