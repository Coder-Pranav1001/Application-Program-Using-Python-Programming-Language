"""
    Description :- Variable number of arguments
	Author :- Pranav R Sonawane
"""
def Display(*No):
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(11,90.89,"pune",True)

if __name__ == "__main__":
    main()