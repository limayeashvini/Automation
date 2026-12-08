#Capitalise the first letter of each word

str1="selenium with python"
words=[]
caps=''
for w in str1.split():
    words.append(w.capitalize())

caps=' '.join(words)
print(caps)