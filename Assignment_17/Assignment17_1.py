
from Arithmetic import *

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    Ans = Add(no1,no2)
    print("Addition is : ",Ans)

    Ans = Sub(no1,no2)
    print("Subtraction is : ",Ans)

    Ans = Mult(no1,no2)
    print("Multiplication is : ",Ans)

    Ans = Div(no1,no2)
    print("Division is : ",Ans)

if __name__ == "__main__":
    main()
