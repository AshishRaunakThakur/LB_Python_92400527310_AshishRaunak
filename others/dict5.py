#WAP to check whether a given key already exists in a dictionary.

dic1 = {"Name" : "Ashish","Age" : 19,"City" : "Samastipur"}

val= input("Enter the element :")

if val in dic1:
    print(val, " exists")
else:
    print(val, " does not exists")
