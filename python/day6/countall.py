#Count letters, digits and special characters
import string

def countAll(str1):
    letter=0
    digit=0
    special=0
    str2=str1.lower()
    for i in str2:
        if i.isalpha():
            letter+=1

        elif i.isdigit():
            digit+=1

        else:
            special+=1

    print(f"Letters {letter}\nDigit {digit} \n Special {special}")

str1="Test@123Py!"
countAll(str1)