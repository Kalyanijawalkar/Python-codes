def Table(Value):
    for i in range(1,11,1):
        print(Value * i)

def main():
    no = int(input("Enter number : "))
    Table(no)

if __name__ == "__main__":
    main()