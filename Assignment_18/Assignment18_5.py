import MarvellousNum

def list_prime(Brr):
    Sum = 0

    for i in Brr:
        if MarvellousNum.ChkPrime(i):
            Sum = Sum + i
    return Sum

def main():
    size = int(input("Enter number of elements: "))
    Arr = []
    
    print("Enter elements:")
    
    for i in range(size):
        no = int(input())
        Arr.append(no)

    Ans = list_prime(Arr)

    print("Addition of prime numbers:", Ans)

if __name__ == "__main__":
    main()
    