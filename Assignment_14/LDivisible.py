ChkDivisible = lambda value : True if value%5 == 0 else False

def main():
    no = int(input("Enter number : "))

    if ChkDivisible(no) == True:
        print("Number is divisible by 5.")
    else:
        print("Number is not divisible by 5.")

if __name__ == "__main__":
    main()