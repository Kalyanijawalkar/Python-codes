square = lambda no : no * no

def main():
    Data = list(map(int, input("Enter numbers: ").split()))

    MData = list(map(square,Data))

    print("Sqaure of every element : ",MData)

if __name__ == "__main__":
    main()