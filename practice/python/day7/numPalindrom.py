#1. Check whether a number is a palindrome (without strings)

def isPalindrom(n):
    original=n
    revnum=0

    while n>0:
        lastD=n%10
        revnum=revnum*10+lastD
        n=n//10

    return revnum==original

n=12321
print(f"Palindrom or not:- {isPalindrom(n)}")