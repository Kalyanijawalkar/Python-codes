CountEven = lambda no : no%2 == 0

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    FData = list(filter(CountEven,Data))

    print("Count of even numbers is : ",len(FData))

if __name__ == "__main__":
    main()
