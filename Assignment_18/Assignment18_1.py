def AddList(Brr):
    Sum = 0

    for i in Brr:
        Sum = Sum + i

    return Sum
def main():
    size = int(input("Enter number of elements: "))
    Arr = []

    print("Enter elements:")

    for i in range(size):
        no = int(input())
        Arr.append(no)

    Ans = AddList(Arr)
    print("Addition is:", Ans)

if __name__ == "__main__":
    main()
