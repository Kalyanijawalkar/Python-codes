Even = lambda no : True if no % 2 == 0 else False

def main():
    Data = list(map(int, input("Enter numbers :  ").split()))

    FData = list(filter(Even,Data))

    print("Even numbers from your list are : ",FData)

if __name__ == "__main__":
    main()