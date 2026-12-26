"""
    Description :- Default Argument
	Author :- Pranav R Sonawane
"""
def Area(Radius, PI):
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    # pass # if function is empty write pass
    Ans = Area(10.5,3.14) # PositionalArgument
    print("Area :",Ans)

    Ans = Area(PI = 3.14,Radius = 10.5) # KeywordArgument
    print("Area :",Ans)

if __name__ == "__main__":
    main()