#Find the longest word in a sentence
def largest_word(s1):
    longest=''
    s2=s1.split()
    for wrd in s2:
        if len(wrd)>len(longest):
            longest=wrd
    return longest

s1="Selenium makes browser automation easy"
print(f"Longest word in '{s1}' is :-{largest_word(s1)}")
