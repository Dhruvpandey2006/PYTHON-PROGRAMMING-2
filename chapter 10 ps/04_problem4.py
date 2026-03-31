class calculator:
    def __init__(self , n):
        self.n = n
    def sqaure(self): 
        print(f"The square is {self.n*self.n}")  
         
    def cube(self): 
        print(f"The cube is {self.n*self.n*self.n}")  
         
    def sqaureroot(self): 
        print(f"The squareroot is {self.n**1/2}") 
        
    @staticmethod
    def hello():
        print("Hello there!")    # oject ka insatnce attribute ki jarrurat nahi hai  isliya staic method
         
a = calculator(4) 
a.sqaure()      
a.cube()      
a.sqaureroot()   
a.hello()