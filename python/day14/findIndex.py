#Find the position of a value without index()


def position(lst,target):

    for i,name in enumerate(lst):
        if name==target:
            return i
        
    return -1


lst=["home", "search", "login", "cart"]
target="my"
print(f"postion of {target} in list is {position(lst,target)}")