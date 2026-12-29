from functools import reduce

Addition = lambda no1,no2 : no1+no2

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    RData = reduce(Addition, Data)

    print("Addition is : ",RData)

if __name__ == "__main__":
    main()