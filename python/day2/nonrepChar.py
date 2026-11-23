#Find the first non-repeating character

def firstNonrep(a):
    count=0
    counted=[]
    for ch in a:
        if ch not in counted:
            count=a.count(ch)
            counted.append(ch)
            if count==1:
                break
    
    return ch

str1="manalim"
print(f"first non rep char is:- {firstNonrep(str1)}")



    