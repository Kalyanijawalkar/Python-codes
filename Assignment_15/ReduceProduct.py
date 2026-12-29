from functools import reduce

Product = lambda no1,no2 : no1*no2

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    RData = reduce(Product, Data)

    print("Multiplication of entered numbers is : ",RData)

if __name__ == "__main__":
    main()