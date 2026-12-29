def largest(value1,value2,value3):
    if value1 > value2 and value3:
        return value1
    elif value2 > value1  and value3:
        return value2
    else:
        return value3

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))
    no3 = int(input("Enter third number : "))

    Ans = largest(no1,no2,no3)

    print("Largest number is : ",Ans)

if __name__ == "__main__":
    main()