def Chkdigit(Value):
    Count = 0

    while Value > 0:
        Value = Value // 10
        Count = Count+1

    return Count

def main():
    no = int(input("Enter number : "))

    Ans = Chkdigit(no)

    print("The total number of digits are : ",Ans)

if __name__ == "__main__":
    main()
