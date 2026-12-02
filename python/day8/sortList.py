#1. Sort a list without sort()
list1 = [64, 25, 12, 22, 11]

temp=list1.copy()
sortedlist=[]
while temp:
    smallest=temp[0]
    for i in range(0, len(temp)):
        if smallest > temp[i]:
            smallest = temp[i]
    temp.remove(smallest)
   # print(smallest)
    sortedlist.append(smallest)
print(sortedlist)

    
    

