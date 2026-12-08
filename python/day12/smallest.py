#Find the smallest number without min()
def small(lst):
    sm=lst[0]
    for i in lst:
        if sm>i:
            sm=i

    print(f"smallest element from  list is {sm}")

lst=[45, 12, 78, 3, 56]
small(lst)