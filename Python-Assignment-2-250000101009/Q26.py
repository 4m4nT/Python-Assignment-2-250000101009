# Assignment 2 - Question 26
age = int(input("Enter your age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote. Wait for", 18 - age, "more year(s)")
