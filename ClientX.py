"""
    Description :- __name__ special built-in variable
	Author :- Pranav R Sonawane
"""
import ServerX

def main():
    print("Inside main : ",__name__) 

    ServerX.Display()

if __name__ == "__main__": # control the execution of certain parts of your code 
    main()