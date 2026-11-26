#Check for an Armstrong number

def isArmstrong(n):
    total=0
    rem=0
    len1=len(str(n))
    
    while n>0:
        rem=n%10
        total=total+(rem**len1)
        n=n//10
    return total

    
        


n=153
total=isArmstrong(n)
if total==n:
    print("number is armstrong")

else:
    print("number is not armstrong")