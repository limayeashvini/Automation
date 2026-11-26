#Find the most frequent element
def mostFreq(lst1):
    count=0
    lastcount=0
    chr1=''
    counted=[]
    for i in lst1:
        if i not in counted:
            counted.append(i)
            lastcount=lst1.count(i)

        if lastcount>count:
            count=lastcount
            chr1=i
    return count,chr1

     
lst1=[2, 3, 2, 5, 3, 2]
lst2=mostFreq(lst1)
print(f"most frequest char from list- {lst1} is {lst2[1]} with count {lst2[0]} ")
