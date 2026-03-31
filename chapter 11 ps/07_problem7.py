class vector:
   def __init__(self, l):
      self.l = l


   def __add__(self, other):
       result = vector(self.x + other.x, self.y + other.y, self.z + other.z)   
       return result     


   def __mul__(self , other ):
         result = self.x * other. x + self.y * other.y + self.z* other.z
         return result
     
   
   def __str__(self):
       return f"vector({self.x}i + {self.y}j + {self.z}k)"
   
   def __len__(self):
       return len(self.l)
v1 = vector([1,2,3])
print(len(v1))