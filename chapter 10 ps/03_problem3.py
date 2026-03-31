class Demo:
    a = 4  
o = Demo() 
print(o.a)  # Prints the class attribute because instance attributes is not present
o.a = 0   #  Prints the Instance attribute because instance attribute is present
print(o.a)
print(Demo.a)  # Prints the class attribute
