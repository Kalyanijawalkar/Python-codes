def Chknum(value):

    if value > 0:
        print("Number is positive")
    elif value < 0:
        print("Number is negative")
    else:
        print("Zero")

def main():
    no = int(input("Enter number : "))

    Chknum(no)

if __name__ == "__main__":
    main()