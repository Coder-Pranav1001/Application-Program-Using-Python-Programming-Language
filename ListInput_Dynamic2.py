"""
    Description :- Accept length of list and data using for loop
	Author :- Pranav R Sonawane
"""
Data = list() # Create empty list using list()

Size = int(input("Enter how many elements you want to store : ")) # Accept list size

print("Enter the elements :")
for i in range(Size):
    no = int(input())
    Data.append(no)

print("Data :",Data)
