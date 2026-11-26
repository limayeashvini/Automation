#Factorial — loop and recursion

def factorial(n):
    fact=1
    for i in range(1,n+1):
        print(i)
        fact=fact*i
        

    return fact

n=5
print(f"factorial of {n} is {factorial(n)}")