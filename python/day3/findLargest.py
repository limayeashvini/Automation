#Find the largest number without max()
def largestNum(lst1):
    num=lst1[0]

    for i in lst1:
        if num<i:
            num,i=i,num

    return num

lst1=[3,6,1,9,22,99,34]

print(f"Largest number in {lst1} is :- {largestNum(lst1)}")
            