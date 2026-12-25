def Revnum(Value):
    Digit = 0
    Rev = 0

    while Value > 0:
        Digit = Value % 10
        Rev = Rev*10 + Digit
        Value = Value // 10

    return Rev


def main():
    no = int(input("Enter number : "))

    Ans = Revnum(no)

    print("Reverse number is : ",Ans)

if __name__ == "__main__":
    main()