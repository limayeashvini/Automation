#Count how many times a value appears
lst=[2, 4, 2, 6, 2, 8]
counted=[]
for i in lst:
    if i not in counted:
        counted.append(i)
        print(f"{i} apeared {lst.count(i)} times")
        
