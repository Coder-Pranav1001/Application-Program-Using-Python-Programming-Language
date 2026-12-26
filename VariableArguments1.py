"""
    Description :- Variable number of arguments
	Author :- Pranav R Sonawane
"""
def Display(*No): # Variable number of arguments
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(10,20,30,40,50)

if __name__ == "__main__":
    main()