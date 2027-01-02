def Add(value1,value2):
    Result = value1 + value2
    return Result

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    Ans = Add(no1,no2)
    print("Addition is : ",Ans)

if __name__ == "__main__":
    main()