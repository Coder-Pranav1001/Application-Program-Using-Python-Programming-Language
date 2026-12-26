"""
    Description :- Default Argument
	Author :- Pranav R Sonawane
"""
def Area(Radius, PI = 3.14): # PI is Default Argument should be at last
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
   Ans = Area(10.5) 
   print(Ans)

   Ans = Area(10.5,7.5) 
   print(Ans)

   Ans = Area(PI = 7.5,Radius = 10.5) # Keyword Argument 
   print(Ans)

if __name__ == "__main__":
    main()