#Rotate a list to the right
#Rotate [1, 2, 3, 4, 5] to the right by 2 positions. Expected: [4, 5, 1, 2, 3].
lst1=[1, 2, 3, 4, 5]
exp=[]
len1=len(lst1)
for i in range(0,2):
    exp=lst1[::-1]
    lst1.pop()
    print(exp)