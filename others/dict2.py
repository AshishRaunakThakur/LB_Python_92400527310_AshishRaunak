'''Write a python program to add a key to a dictionary.
sample Dictionary :{0:10, 1:20}
expected result :{0:10, 1:20, 2:30}'''

dict1= {0 : 10,1 : 20}

dict2= {2 : 30}

dict1.update(dict2)

print(dict1)
