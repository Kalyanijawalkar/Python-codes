Chkodd = lambda value : True if value%2 == 1 else False

def main():
    no = int(input("Enter number  to check whether number is ODD: "))

    if Chkodd(no) == True:
        print("True.")
    else:
        print("False.")

if __name__ == "__main__":
    main()