#Check whether a list is sorted

def isSorted(lst):
    resut=False
    for i in range(0,len(lst)-1):
        if lst[i]<lst[i+1]:
            resut=True
        else:
            resut=False

    return resut


lst=[1, 3, 5, 7, 9]
print(f"is list sorted? {isSorted(lst)}")