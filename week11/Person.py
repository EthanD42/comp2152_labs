

class Person:
    def __init__(self, name, age, height):
        self.__name = name
        self.__age = age
        self.__height = height
        print("Constructing the Person object")
        self.public_prop = "I'm public"


    # def get_name(self):
    #     return self.__name
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, name):
        self.__name = name

    def get_age(self):
        return self.__age

    def get_height(self):
        return self.__height        
    
    # def set_name(self, name):
    #     self.__name = name
    

    def __del__(self):
        print("The garbage collector is automatically destroying the Person object")

oneperson = Person("Mark", 20, 6)

print(oneperson.name)
print(oneperson.get_age())
print(oneperson.get_height())

print(oneperson.public_prop)

# print(oneperson.name)


oneperson.name = "Anna"

print(oneperson.name)

