#wap to sum all the item in a list.

list1=[10,20,30,40,50]

total = 0
for i in list1:
    total = total + i

print("Sum of all items:", total)

#WAP TO MULTIPLY ALL THE ITEM IN A LIST

list1=[1,2,3,4,5]

total = 1
for i in list1:
    total = total * i

print("Sum of all items:", total)

# WAP to remove specific element from a list.

list1=[1,2,3,4,5]
element = int(input("Enter element to remove: "))

list1.remove(element)

print("Updated list:", list1)
