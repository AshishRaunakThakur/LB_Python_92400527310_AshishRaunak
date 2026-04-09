# WAP to addition, subtraction, multiplication, division of all numbers in a list

list1 = [3, 8, 6]

add = 0
for i in list1:
    add = add + i
print("Addition =", add)

sub = list1[0]
for i in list1[1:]:
    sub = sub - i
print("Subtraction =", sub)

mul = 1
for i in list1:
    mul = mul * i
print("Multiplication =", mul)

div = list1[0]
for i in list1[1:]:
    div = div / i
print("Division =", div)
