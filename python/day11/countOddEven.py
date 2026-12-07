#Count even and odd numbers in a list

def countEvenOdd(lst):
    even=0
    odd=0
    for i in lst:
        if (i%2)==0:
            even+=1
        else:
            odd+=1

    print(f"count of even numbers= {even}\ncount of odd numbers= {odd}")




lst1=[12, 7, 9, 20, 33, 4]
countEvenOdd(lst1)