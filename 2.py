a = 10
b = 3
print(a + b, a - b)


x = 7
print(type(x))

x = "25"
print(type(x))

x = 10
x = x + 5
x = "Done"
print(x)

a = 3
b = 4.0
print(a * b)

age = "20"
print(int(age) + 1)

x = input("Enter a number: ")
print(x + x)
# The user types: 7

a = 5
b = 2
print(a / b)

a = 5
b = 2
print(a // b, a % b)

print(5 == 5.0)

print("5" == 5)

marks = 75
if marks >= 50:
    print("Pass")
else:
    print("Fail")

num = 0
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero.")

x = 15
if x % 2 == 0:
    print("Even")
else:
    print("Odd")

a = 8
b = 12
if a > b:
    print(a)
else:
    print(b)


temp = 30
if temp > 35:
    print("Hot")
elif temp > 15:
    print("Mild")
else:
    print("Cold")


x = 5
if x > 3 and x < 10:
    print("Inside")
else:
    print("Outside")


age = 16
has_permission = "true"
if age >= 18 or has_permission:
    print("Allowed")
else:
    print("Not Allowed")


x = 10
if x > 5:
    print("A")
if x > 8:
    print("B")


x = 20
if x > 20:
    if x > 30:
        print("Big")
    else:
        print("Medium")
else:
    print("Small")