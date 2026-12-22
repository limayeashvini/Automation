#Count word frequency in a sentence

def wordFreq(sentence):
    sent1=sentence.split()
    counted=[]
    for wrd in sent1:
        if wrd not in counted:
            counted.append(wrd)
            print(f"{wrd} frequency in sentanse is {sent1.count(wrd)}")



sentence = "test the login test the logout"
wordFreq(sentence)
