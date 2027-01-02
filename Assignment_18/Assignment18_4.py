def frequency(Brr,value):
    count = 0

    for i in Brr:
        if i == value:
            count = count+1
    return count

def main():
    size = int(input("Enter number of elements:"))
    Arr = []

    print("Enter elements:")

    for i in range(size):
        no = int(input())
        Arr.append(no)

    no = int(input("Enter number to check frequency:"))

    Ans = frequency(Arr,no)
    print("Frequency is:",Ans)

if __name__ == "__main__":
    main()