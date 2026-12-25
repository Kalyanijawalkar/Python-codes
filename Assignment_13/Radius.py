def area(value1,value2 = 3.14):
    circlearea = value1*value1 * value2
    return circlearea

def main():
    no = int(input("Enter radius:"))

    Ans = area(no)

    print("Area of circle is : ",Ans)

if __name__ == "__main__":
    main()