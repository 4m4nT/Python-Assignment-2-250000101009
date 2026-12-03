# Assignment 2 - Question 28
ch = input("Enter a character: ")
if len(ch) == 1 and ch.isalpha():
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Please enter a single alphabet")
