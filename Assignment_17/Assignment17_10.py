def Adddigits(value):
    add = 0

    while value > 0:
        digit = value % 10
        add = add + digit
        value = value // 10 

    return add

def main():
    no = int(input("Enter number: "))

    Ans = Adddigits(no)

    print("Addition of total digits is : ",Ans)

if __name__ == "__main__":
    main()