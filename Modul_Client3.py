"""
    Description :- Imports specific object/function
	Author :- Pranav R Sonawane
""" 
from Arithematic import Addition,Substraction # import specific function from Arithematic modul

def main():
    Value1 = int(input("Enter First Number : ")) 
    Value2 = int(input("Enter Second Number : "))

    Ans = Addition(Value1,Value2)
    print("Addition is :",Ans)

    Ans = Substraction(Value1,Value2)
    print("Substraction is :",Ans)

if __name__ == "__main__": # Starter
    main()
 