#Sum of digits of a number

def sumOfDigit(n):
    total=0
    while n>0:
        total=total+(n%10)
        n=n//10
    print(f"sum of digits of number is {total}")

n=2347
sumOfDigit(n)