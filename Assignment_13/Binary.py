def convertbinary(value):
    binary = ""

    while value > 0:
        temp = value % 2
        binary = str(temp) + binary
        value = value // 2

    return binary

    
def main():
    no = int(input("Enter number:"))

    Ans = convertbinary(no)

    print("Binary equivalent number is : ",Ans)


if __name__ == "__main__":
    main()
