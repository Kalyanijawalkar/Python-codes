def Revnum(Value):
    Temp = Value
    Digit = 0
    Rev = 0

    while Value > 0:
        Digit = Value % 10
        Rev = Rev*10 + Digit
        Value = Value // 10

    if Temp == Rev:
        return True
    else:
        return False

def main():
    no = int(input("Enter number : "))

    Ans = Revnum(no)

    if Ans == True:
        print("Palindrome Number")
    else:
        print("Not Palindrome Number")


if __name__ == "__main__":
    main()