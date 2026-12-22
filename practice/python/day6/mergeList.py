'''Merge two sorted lists without sort()
Merge [1, 4, 7] and [2, 3, 8, 9] into one sorted list without using sort() or sorted(). Expected: [1, 2, 3, 4, 7,
8, 9].'''

def mergeList(s1,s2):
    i=j=0
    sort=[]
    while i<len(s1) and j<len(s2):
        if s1[i]<=s2[j]:
            sort.append(s1[i])
            i += 1
        else:
            sort.append(s2[j])
            j += 1

    return sort

s1=[1, 4, 7]
s2=[2, 3, 8, 9]

print(f"Sorted list {mergeList(s1,s2)}")
