
length = lambda text: True if len(text) > 5 else False

def main():
    Data = list(input("Enter strings : ").split())

    FData = list(filter(length, Data))

    print("Strings which are having length 5 are : ",FData)

if __name__ == "__main__":
    main()