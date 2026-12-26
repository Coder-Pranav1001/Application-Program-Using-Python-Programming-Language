"""
    Description :- Generic Function 
	Author :- Pranav R Sonawane
"""
def Addition(No1, No2):
    Result = None 
    Result = No1 + No2
    return Result

def main():
    Ans = Addition(10, 11)
    print("Addition is :",Ans)

    Ans = Addition(10.2, 11.5)
    print("Addition is :",Ans)

    Ans = Addition("Jay ", "Ganesh")
    print("Addition is :",Ans)

if __name__ == "__main__":
    main()

# Dynamicaly type and Loosely coupled