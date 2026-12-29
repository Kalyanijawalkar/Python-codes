from functools import reduce

Maximum = lambda no1,no2 : max(no1,no2)

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    RData = reduce(Maximum, Data)

    print("Maximum number from your lis is : ",RData)

if __name__ == "__main__":
    main()