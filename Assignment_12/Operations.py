def Addition(Value1,Value2):
    Result = Value1 + Value2
    return Result

def Subtraction(Value1,Value2):
    Result = Value1 - Value2
    return Result

def Multiplication(Value1,Value2):
    Result = Value1 * Value2
    return Result

def Division(Value1,Value2):
    Result = Value1 // Value2
    return Result

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    Ans = Addition(no1,no2)
    Sub = Subtraction(no1,no2)
    Mul = Multiplication(no1,no2)
    Div = Division(no1,no2)

    print("Addition is : ",Ans)
    print("Subtraction is : ",Sub)
    print("Multiplication is : ",Mul)
    print("Division is : ",Div)

if __name__ == "__main__":
    main()
    