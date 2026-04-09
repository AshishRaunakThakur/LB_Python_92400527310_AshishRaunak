#WAP to check whether an element exists within a tuple.

tuple = [3,8,6,27,7]
a = int(input("Enter and search number:"))

if a in tuple:
    print(f"{a} exists in the tuple.")
else:
    print(f"{a} not exists in the tuple.")
