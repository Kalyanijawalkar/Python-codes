Divisible = lambda no : True if (no % 3 == 0) and (no % 5 == 0) else False

def main():
    Data = list(map(int, input("Enter numbers : ").split()))

    FData = list(filter(Divisible, Data))

    print("Numbers which are divisible by 3 and 5 both are : ",FData)

if __name__ == "__main__":
    main()