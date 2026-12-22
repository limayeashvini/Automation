#Find the missing number

def missingNum(list1):
    num=len(list1)
    print(num)
    i=1

    for j in list1:
        while i<j:
            print(f"missing number:-{i}")
            i+=1
        i+=1
        

list1=[1, 2, 4, 5, 6]
missingNum(list1)

