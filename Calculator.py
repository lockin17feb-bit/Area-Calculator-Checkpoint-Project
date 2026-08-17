print("====================")
print(" Area Calculator📐")
print("====================")
import math
print("Choose the shape to calculate the area:")
print("1. Circle")
print("2. Rectangle")
print("3. Triangle")
print("4. Square")
print("5. Exit")

shape = int(input("Enter the number corresponding to the shape: "))

if shape == 1:
    radius = float(input("Enter the radius of the circle: "))
    area = math.pi * radius ** 2
    print("The area of the circle ⭕ is:",round(area, 2))
elif shape == 2:
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    area = length * width
    print("The area of the rectangle ▢ is:",round(area, 2))
elif shape == 3:
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    area = 0.5 * base * height
    print("The area of the triangle △ is:",round(area, 2))
elif shape == 4:
    side = float(input("Enter the side length of the square: "))
    area = side ** 2
    print("The area of the square ▢ is:",round(area, 2))
elif shape == 5:
    print("Exiting the program. Goodbye!")
else:
    print("Invalid choice. Please select a valid option.")
 