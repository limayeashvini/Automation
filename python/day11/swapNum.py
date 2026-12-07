#Swap two numbers without a third variable
a=10
b=20
'''a,b=b,a
print(f"value of a {a} value of b {b}")'''

#another approach
a=a+b
b=a-b
a=a-b
print(f"value of a {a} value of b {b}")