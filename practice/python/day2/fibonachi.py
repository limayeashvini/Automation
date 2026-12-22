#Print the Fibonacci series

def fib(num):
    a,b=0,1
    for i in range(0,num):
        print(a)
        a,b=b,a+b
    
fib(10)