#Define a function without parameter.

def hello():
    print("Hello, world...!")
hello()

#Define a function to greet a person.

def greet(name):
    print(f"Hello, {name}!")
greet("Ashish")

#Define a function to add two numbers.

def add(x, y):
    return x + y
result = add(5, 3)
print(f"The sum is: {result}")

#Define a function to calculate the area of a rectangle.

def calculate_area(length, width):
    return length * width
area = calculate_area(4, 5)
print(f"The area is: {area}")
