#2. Reverse each word but keep the word order

sent="Selenium with Python"
lst1=sent.split()
revSent=[]
print(lst1)
temp=''

for wrd in lst1:
    for ch in wrd:
        temp=ch+temp

    revSent.append(temp)
    temp=''

print(str(revSent))

