#Build a dictionary from two lists
keys = ["username", "password", "role"]
values = ["tomsmith", "secret", "admin"]
dict={}
for i in range(len(keys)):
    dict[keys[i]]=values[i]
    

print(dict)
