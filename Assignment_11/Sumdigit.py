def Sumdigit(Value):
    Sum = 0
    Digit = 0

    while Value > 0:
        Digit = Value % 10
        Sum = Sum + Digit
        Value = Value // 10

    return Sum

def main():
    no = int(input("Enter number : "))

    Ans = Sumdigit(no)

    print("Sum of digits : ",Ans)

if __name__ == "__main__":
    main()