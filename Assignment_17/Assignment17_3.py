def factorial(value):
    fact = 1

    for i in range(1,value+1,1):
        fact = fact * i

    return fact

def main():
    no = int(input("Enter number : "))

    Ans = factorial(no)
    print("Factorial is : ",Ans)

if __name__ == "__main__":
    main()