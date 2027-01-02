def ChkNum(value):
    if value % 2 == 0:
        return True
    else:
        return False

def main():
    no = int(input("Enter your number to check whether it is even or odd : "))

    Ans = ChkNum(no)

    if Ans == True:
        print("Even number")
    else:
        print("Odd number")

if __name__ == "__main__":
    main()