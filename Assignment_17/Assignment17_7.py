def pattern(value):

    for i in range(value):
        for j in range(1,value+1):
            print(j, end="\t")

        print()
        
def main():
    no = int(input("Enter number: "))

    pattern(no)

if __name__ == "__main__":
    main()