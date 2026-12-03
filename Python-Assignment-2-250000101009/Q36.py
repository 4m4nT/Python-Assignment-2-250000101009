# Assignment 2 - Question 36
n = int(input("Enter an integer: "))
neg = n < 0
n = abs(n)
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n //= 10
print("Reversed number =", -rev if neg else rev)
