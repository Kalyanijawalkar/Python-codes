def chkperfect(value):
    sum = 0

    for i in range(1,value,1):
        if value % i == 0:
            sum = sum + i 

    if sum == value:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

def main():
    no = int(input("Enter number:"))

    chkperfect(no)

if __name__ == "__main__":
    main()