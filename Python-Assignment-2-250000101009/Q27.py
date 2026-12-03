# Assignment 2 - Question 27
m = float(input("Enter marks (0-100): "))
if m >= 90:
    g = "A+"
elif m >= 80:
    g = "A"
elif m >= 70:
    g = "B"
elif m >= 60:
    g = "C"
elif m >= 50:
    g = "D"
elif m >= 40:
    g = "E"
else:
    g = "F"
print("Grade:", g)
