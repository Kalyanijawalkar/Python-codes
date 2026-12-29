find_max = lambda value1, value2 : max(value1,value2)

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    result = find_max(no1,no2)

    print("Maximum number is : ",result)

if __name__ == "__main__":
    main()