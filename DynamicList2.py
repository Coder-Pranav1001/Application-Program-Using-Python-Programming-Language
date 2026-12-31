"""
    Description :- Pass the List
	Author :- Pranav R Sonawane
"""
def Summation(Values):
    print("Values from summation function : ",Values)
    
def main():
    Data = [] # List creation

    Size = int(input("Enter number of elements : "))

    print("Please enter the elements")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    Summation(Data) # pass list to summation function

if __name__ == "__main__": 
    main()