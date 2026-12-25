def prt(value):
    for i in range(value, 0 , -1):
        print(i, end=" ")

def main():
    no = int(input("Enter number : "))
    
    prt(no)

if __name__ == "__main__":
    main()