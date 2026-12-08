#Sum of even numbers from 1 to N

def evenSum(n):
    sumE=0
    for i in range(1,n+1):
        if i%2==0:
            sumE=sumE+i
    print(f"sum of even numbers from 1 to {n} is {sumE}")


n=7
evenSum(n)