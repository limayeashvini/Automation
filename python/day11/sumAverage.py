#Find the sum and average without sum()

def sum(lst):
    add=0
    for i in lst:
        add=i+add

    return add       

def avg(sum,len1):
    average=sum/len1
    return average

lst=[45, 78, 62, 90, 55]
sum=sum(lst)
avg=avg(sum,len(lst))
print(f"sum:- {sum}\naverage:- {avg}")