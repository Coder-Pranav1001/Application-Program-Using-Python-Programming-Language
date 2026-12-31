"""
    Description :- Accept length of list and data using for loop
	Author :- Pranav R Sonawane
"""
def main():
    Data = [] # empty list creation using [] brackets

    Size = int(input("Enter number of elements :"))

    print("Please enter the elements")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("User entered data :",Data) 

if __name__ == "__main__":
    main()