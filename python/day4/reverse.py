#Reverse the words in a sentence

def reverse(s1):
    s2=''
    for w in s1.split():
        s2=w+' '+s2


    return s2.strip()


s1="I love selenium testing"

print(f"original sentance:- {s1}\n reversed sentance :- {reverse(s1)}")