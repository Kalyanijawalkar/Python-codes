def Cube(Value1):
    return Value1 * Value1 * Value1

def main():
    no = int(input("Enter first number : "))

    Ans = Cube(no)
    print("Cube is : ",Ans)

if __name__ == "__main__":
    main()