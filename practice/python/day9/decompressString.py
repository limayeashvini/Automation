#Expand a compressed string

str1 = "a2b3c4"
r = ""
for i in str1:
    if i.isdigit():
      r+=prev*int(i)

    else:
       prev=i

print(r)
