def pattern(value):

    for i in range(value):
        for j in range(value):
            print("*", end=" ")

        print()
    
def main():
    no = int(input("Enter number : "))

    pattern(no)

if __name__ == "__main__":
    main()