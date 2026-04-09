''''#WAP to get smallest and largest number from the list.

list=[25,45,28,34,59,42,15,17,81,94]

for i in list:'''

list1=[25,45,28,34,59,42,15,17,81,94]

smallest = list1[0]
largest = list1[0]

for num in list1:
    if num < smallest:
        smallest = num
    if num > largest:
        largest = num

print("Smallest number is:", smallest)
print("Largest number is:", largest)


    
