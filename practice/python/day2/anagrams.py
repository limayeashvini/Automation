#Check whether two strings are anagrams
#1.by sorting
'''def anagram(str1, str2):
    if sorted(str1)==sorted(str2):
        return True
    else:
        return False

str1="ashvini"
str2="ashvnni"
print(f"strings are anagram? {anagram(str1,str2)}")'''

#by checking each letter

def anagram(str1, str2):
    if len(str1) != len(str2):
        return False
    remaining = list(str2)
    for ch in str1:
        if ch in remaining:
            remaining.remove(ch)   # use up this letter
        else:
            return False
    return True

print(anagram("ashvini", "ashvnni"))   # False
print(anagram("listen", "silent"))     # True


                