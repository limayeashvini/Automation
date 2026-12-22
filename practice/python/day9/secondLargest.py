#1. Find the second-largest number in one pass
lst1=[12, 35, 1, 10, 34, 35]
lst2=set(lst1)
largest=0
sLargest=0
for i in lst2:
    if i > largest:
        sLargest = largest   # old largest moves down
        largest = i
    elif i != largest and i > sLargest:
        sLargest = i




print(largest,sLargest)