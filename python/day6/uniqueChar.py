#Check whether all characters are unique
def isUnique(str1):
    str2=str1.lower()
    count=0
    isUnique=True
    for ch in str2:
        if str2.count(ch)>=2:
            isUnique=False
            break

    return isUnique

str1="ashvi"
print(f"is all characters from '{str1}' is unique? {isUnique(str1)}")