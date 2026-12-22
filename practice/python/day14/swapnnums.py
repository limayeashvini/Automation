#Swap the first and last items of a list

def swap(lst):

    lst[0],lst[-1]=lst[-1],lst[0]
    print(f"updated list {lst}")


lst1=[10, 20, 30, 40, 50]
swap(lst1)