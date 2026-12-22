#Convert strings to numbers safely (try / except)

def onlyNum(lst1):
    nums=[]
    for item in lst1:
        try:
            nums.append(int(item))
        except ValueError:
            print(f"skipping {item} not whole number")

    print(f"whole number list{nums}")

    return 




lst1=["10", "abc", "25", "", "7.5"]
onlyNum(lst1)