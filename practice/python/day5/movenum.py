#Move all zeros to the end

def movNum(lst):
    count=0
    nonZero=[]
    for i in lst:
        if i==0:
            count+=1
        else:
            nonZero.append(i)

    result=nonZero+[0]*count
    return result

lst1=[0, 1, 0, 3, 12]
print(movNum(lst1))