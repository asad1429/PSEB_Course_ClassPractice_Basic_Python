# Triangle checker

a = int(input("Enter the first side of the triangle: "))
b = int(input("Enter the second side of the triangle: "))
x = int(input("Enter the third side of the triangle: "))

if a + b < x or a + x < b or b + x < a:
    print("The triangle is not valid.")
elif a==b and b==x:
    print("The triangle is equilateral.")
elif a==b or b==x or a==x:
    print("The triangle is isosceles.")
else:
    print("The triangle is scalene.")