def minimum(Brr):
    return min(Brr)

def main():
    size = int(input("Enter number of elements:"))
    Arr = []

    print("Enter elements:")

    for i in range(size):
        no = int(input())
        Arr.append(no)

    Ans = minimum(Arr)
    print("Minimum number is: ",Ans)

if __name__ == "__main__":
    main()