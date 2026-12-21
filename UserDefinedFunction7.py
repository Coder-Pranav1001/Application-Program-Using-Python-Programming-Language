"""
    Description :- Accept the input and perform the addition and substraction
	Author :- Pranav R Sonawane
"""
def Addition(No1,No2):
    Result = 0
    Result = No1 + No2 # Business Logic
    return Result

def Substraction(No1,No2):
    Result = 0
    Result = No1 - No2 # Business Logic
    return Result

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Addition(Value1,Value2)
    print("Addition is :",Ans)

    Ans = Substraction(Value1,Value2)
    print("Substraction is :",Ans)

if __name__ == "__main__": # Starter
    main()
 