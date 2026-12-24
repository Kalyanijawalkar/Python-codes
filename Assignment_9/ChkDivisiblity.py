def ChkDivisible(Value1):
    if Value1 % 3 == 0 and Value1 % 5 == 0:
        return True
    else:
        return False

def main():
    no = int(input("Enter first  number : "))

    Ans = ChkDivisible(no)

    if Ans == True:
        print("It is divisible.")
    else:
        print("It is not divisible.")


if __name__ == "__main__":
    main()