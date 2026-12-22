#Merge two dictionaries and add values for common keys
dict1={"pass": 40, "fail": 3}
dict2={"pass": 35, "fail": 5, "skip": 2}
dict3=dict1.copy()
for k,v in dict2.items():
    if k in dict3:
        dict3[k]=dict3[k]+v

    else:
        dict3[k]=v

print(dict3)