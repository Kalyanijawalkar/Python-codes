def Display(Value):

    for i in range(Value):
        print("*", end=" ")

def main():
    no = int(input("Enter number:"))
    Display(no)

if __name__ == "__main__":
    main()