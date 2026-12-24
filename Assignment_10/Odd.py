def ChkOdd(Value):

    for i in range(1,Value+1,2):
        print(i)

def main():
    no = int(input("Enter number : "))

    ChkOdd(no)

if __name__ == "__main__":
    main()