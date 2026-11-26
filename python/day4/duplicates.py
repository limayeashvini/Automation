#Find the duplicate elements

def findDuplicates(lst1):
    dupl=[]
    counted=[]
    count=0
    for n in lst1:
        if n not in counted:
            
            count=lst1.count(n)
            counted.append(n)

            if count>=2:
                dupl.append(n)

    return dupl



lst1=[3, 7, 3, 9, 7, 3, 1]

print(f"Duplicate items from list are:- {findDuplicates(lst1)}")