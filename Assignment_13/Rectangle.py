def area(value1,value2):
    rectanglearea = value1 * value2
    return rectanglearea

def main():
    no1 = float(input("Enter length:"))
    no2 = float(input("Enter width:"))

    Ans = area(no1,no2)

    print("Area of rectangle is : ",Ans)

if __name__ == "__main__":
    main()