#Find the length of a string without len()
def findLen(str1):
    counter=0
    for i in str1:
        counter+=1
    return counter

str1="automation"
print(f"Len of string is {findLen(str1)}")
