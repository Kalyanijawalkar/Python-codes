def Chklength(check):

    return(len(check))

def main():
    name = input("Enter name to check the length : ")

    Result = Chklength(name)

    print("Length of entered name is : ",Result)

if __name__ == "__main__":
    main()