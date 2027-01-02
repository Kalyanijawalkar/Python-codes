def digits(value):
        count = 0

        while value > 0:
             value = value // 10
             count = count + 1

        return count

def main():
    no = int(input("Enter number to known digits : "))

    Ans = digits(no)

    print("Total digits:",Ans)

if __name__ == "__main__":
    main()