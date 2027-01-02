def Prime(value):
    count = 0

    for i in range(1,value+1,1):
        if value % i == 0:
            count = count + 1

    return count

def main():
    no = int(input("Enter number to check whether it is prime or not : "))

    Ans = Prime(no)

    if Ans == 2:
        print("Prime number.")
    else:
        print("Non-prime number.")

if __name__ == "__main__":
    main()