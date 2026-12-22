#Find the most frequent character in a string
def freq(str1):
    str2=str1.lower()
    counted=[]
    count=0
    prevcount=0
    char1=''
    for ch in str2:
        if ch not in counted:
            counted.append(ch)
            count=str2.count(ch)


        if count>prevcount:
            prevcount=count
            char1=ch

    print(char1,prevcount)

str1="automation testing"
freq(str1)
        
