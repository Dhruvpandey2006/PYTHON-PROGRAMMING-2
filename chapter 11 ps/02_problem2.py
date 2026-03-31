class Animals:
    pass

class Pets(Animals):
    pass

class Dog(Pets):
    @staticmethod
    def bark():
        print("BOw BOw!")
        
        
d = Dog() 
d.bark()