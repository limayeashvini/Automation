#Count vowels and consonants

import string

def vowelsConst(str1):
    str2=str1.lower()
    vow=0
    const=0
    for i in str2:
        if i in string.ascii_letters:
            if i in 'aeiou':
                vow+=1
            else:
                const+=1

    return vow,const

str1="ab nop"
result=vowelsConst(str1)
print(f"number of vowels:-{result[0]} number of consonants:- {result[1]}")


