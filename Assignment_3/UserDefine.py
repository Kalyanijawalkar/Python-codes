def multiplication(Value1,Value2):
    Result = 0
    Result = Value1 * Value2
    return Result

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter seccond number : "))


    Ans = multiplication(No1,No2)
    print("Multiplication of given two numbers is : ",Ans)

if __name__ == "__main__":
    main()