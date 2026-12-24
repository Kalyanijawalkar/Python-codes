def Factorial(Value):
    Fact = 1 

    for i in range(Value,1,-1):
        Fact = Fact * i

    return Fact

def main():
    no = int(input("Enter number : "))

    Ans = Factorial(no)
    print("Factorial is : ",Ans)

if __name__ == "__main__":
    main()