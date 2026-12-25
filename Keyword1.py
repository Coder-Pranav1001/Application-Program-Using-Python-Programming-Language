"""
    Description :- Keyword Argument
	Author :- Pranav R Sonawane
"""
def Display(Name, Marks, Age):
    print("Student Name :",Name)
    print("Student Name :",Marks)
    print("Student Name :",Age)

def main():
    Display(Age = 34, Name = "RAHUL",Marks =78.90)
    # Display(Name = "Pooja", Age = 36, 90.89) -> Not Allowed

if __name__ == "__main__":
    main()