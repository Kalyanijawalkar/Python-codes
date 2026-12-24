def Naturalno(Value):
    Sum = 0 

    for i in range(1,Value+1,1):
        Sum = Sum + i

    return Sum

def main():
    no = int(input("Enter number : "))

    Ans = Naturalno(no)
    print("Sum of natural number is : ",Ans)

if __name__ == "__main__":
    main()