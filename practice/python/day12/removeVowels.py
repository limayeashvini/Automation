#Remove vowels from a string
def rmvowels(str1):
    str2=''
    str1=str1.lower()
    for i in str1:
        if i not in 'aeiou':
            str2+=i

    print(f"string after removing vowels:- {str2}")

str1="Automation testing"
rmvowels(str1)