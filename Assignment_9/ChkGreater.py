def ChkGreater(Value1,Value2):
    if Value1 > Value2:
        print(Value1,"Is Greater.")
    else:
        print(Value2,"Is Greater.")

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    Ans = ChkGreater(No1,No2)

if __name__ == "__main__":
    main()