#Count words and characters in a sentence

def words(str1):
    str2=str1.split()
    wrdCounter=0
    print(f"words in string are {len(str2)}")

def chars(str1):
    counter=0
    for ch in str1:
        if ch!=' ':
            counter+=1
    print(f"charachters in string are {counter}")




str1="Selenium makes testing easy"
words(str1)
chars(str1)