def marksresult(marks):

    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    no = int(input("Enter marks:"))

    marksresult(no)

if __name__ == "__main__":
    main()