find_min = lambda value1,value2 : min(value1,value2)

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    result = find_min(no1,no2)

    print("Minimum number is : ",result)

if __name__ == "__main__":
    main()