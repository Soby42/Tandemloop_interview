a = int(input("Enter a number: "))
if a % 2 == 0:
    a -= 1
print(*range(1, 2*a, 2))
