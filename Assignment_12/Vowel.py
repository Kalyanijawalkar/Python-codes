def vowel(char):
    if char.lower() in "aeiou":
        print("Vowel")
    else:
        print("Constant")

def main():
    ch = input("Enter a character: ")

    vowel(ch)

if __name__ == "__main__":
    main()