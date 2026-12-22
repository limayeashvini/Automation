'''Flatten a nested list
Flatten [1, [2, 3], [4, [5, 6]], 7] into a single list.
Expected: [1, 2, 3, 4, 5, 6, 7].'''

lst1=[1, [2, 3], [4, [5, 6]], 7]
explst=[]

for item in lst1:
    if isinstance (item,list):
        for i in item:
            explst.append(i)

    else:
        explst.append(item)

print(f"Flaten list{explst}")