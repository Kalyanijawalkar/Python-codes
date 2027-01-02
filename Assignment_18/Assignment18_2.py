def Maximum(Brr):
        return max(Brr)

def main():
    size = int(input("Enter number of elements: "))
    Arr = []

    print("Enter elements:")

    for i in range(size):
        no = int(input())
        Arr.append(no)

    Ans = Maximum(Arr)
    print("Maximum number: ",Ans)

if __name__ == "__main__":
    main()