#Compress a string

str1='aaabbcdddd'
count=0
counted=[]
str2=''
for s in str1:
    if s not in counted:
        count=str1.count(s)
        counted.append(s)
        str2=str2+s+str(count)

print(str2)

