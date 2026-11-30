#Find the first repeating element

def firstRep(lst1):
    counted=[]
    rep=0
    for i in lst1:
        if i in counted:
            rep=i
            break
        else:
            counted.append(i)

    return rep

lst=[1,4,2,6,7,3,4]
print(f"First repeated item {firstRep(lst)}")
            
