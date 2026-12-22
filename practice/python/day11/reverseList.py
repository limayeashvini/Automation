#Reverse a list without reverse() or slicing
numbers = [1, 2, 3, 4, 5]
reversed=[]
for i in range(len(numbers)-1,-1,-1):
    reversed.append(numbers[i])
print(reversed)