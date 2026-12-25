def ChkPrime(Value):
    if Value > 1:
        for i in range(2,Value):
            if Value % i == 0:
                print("Not Prime")
                break
        else:
            print("Prime")
    else:
        print("Not Prime")

def main():
    no = int(input("Enter number : "))

    ChkPrime(no)

if __name__ == "__main__":
    main()