#Check whether one string is a rotation of another

def isStrRot(s1,s2):
    if len(s1)!=len(s2):
        return False

    else:
        return s2 in(s1+s1)

s1="abcd"
s2="cdab"
print(f"is String Rotation? {isStrRot(s1,s2)}")