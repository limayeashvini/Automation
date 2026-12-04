#Valid palindrome — ignore spaces, punctuation and case

def palindrom(str1):
    str2=str1.lower()
    content=[]
    for i in str1:
        if i.isdigit() or i.isalpha():
            content.append(i)

    if content==content[::-1]:
        print("palindrom")
    else:
        print("not palindrom")

palindrom("1ma,da m1")

        

    