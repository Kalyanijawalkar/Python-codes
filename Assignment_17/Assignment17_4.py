def Addfact(value):
    Ret = 0

    for i in range(1,value):
        if value % i == 0:
            Ret = Ret + i

    return Ret    

def main():
    no = int(input("Enter number : "))

    Ans = Addfact(no)
    print("Addition on factors is : ",Ans)

if __name__ == "__main__":
    main()