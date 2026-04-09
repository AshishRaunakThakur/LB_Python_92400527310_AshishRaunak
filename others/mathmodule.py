import math
import greetings

name = input("Enter your name: ")
greetings.say_hello(name)

num = float(input("Enter a number to find square root: "))
print("Square root:", math.sqrt(num))

base = float(input("Enter base: "))
exp = float(input("Enter exponent: "))
print("Power:", math.pow(base, exp))

print("Value of PI:", math.pi)

greetings.say_goodbye(name)
