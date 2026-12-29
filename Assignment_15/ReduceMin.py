from functools import reduce

Minimum = lambda no1,no2: min(no1,no2)

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    RData = reduce(Minimum, Data)

    print("Minimum number from your list is : ",RData)

if __name__ == "__main__":
    main()