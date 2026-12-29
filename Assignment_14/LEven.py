Chkeven = lambda value : True if value%2 == 0 else False

def main():
    no = int(input("Enter number  to check whether number is Even: "))

    if Chkeven(no) == True:
        print("True.")
    else:
        print("False.")

if __name__ == "__main__":
    main()