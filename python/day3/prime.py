#Check whether a number is prime
def isPrime(n):
    count=0
    if isinstance(n,int) and n>=2:
        for i in range(2,(n-1)):

            if n%i==0:
                count+=1
                
        if count>=1:
            print("not prime")

        else:
            print("prime")
                

    else:
        print("enter valid number")

isPrime(12)
        