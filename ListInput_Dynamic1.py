"""
    Description :- Accept data using for loop
	Author :- Pranav R Sonawane
"""
Data = list() # Create empty list

print("Enter the elements :")
for i in range(3):
    no = int(input()) # Accept data 
    Data.append(no)

print("Data :",Data)
