def Divisible(value):

    if value % 5 == 0:
        return True
    else:
        return False
    
def main():
    no = int(input("Enter number : "))

    Ans = Divisible(no)

    if Ans == True:
        print("True")
    else:
        print("False")

if __name__ == "__main__":
    main()