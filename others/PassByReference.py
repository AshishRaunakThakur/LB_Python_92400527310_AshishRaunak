#Pass By Reference.

def modify_listN(my_list):
    my_list.append(4)
    print("Inside the function :", my_list)

str = ["hello..","dear","students"]
modify_listN(str)
print("Outside the function :", str)
