# class Animal:
#     def sound(self):
#         return "sound"
# class Dog(Animal):
#     def sound(self):
#         return "Bark"
# d=Dog()
# print(d.sound())

class Animal:
    def speak(self):
        return "Animal sound"


class Dog(Animal):
    def speak(self):
        return "Woof"


print(Dog().speak())