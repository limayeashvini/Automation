#Separate positive and negative numbers

def sep(nums):
    positive=[]
    negetive=[]
    for i in nums:
        try:
            if i<0:
                negetive.append(i)
            if i>=0:
                positive.append(i)
        except ValueError as e:
            print(e)
    print(f"positive numbers:- {positive}")
    print(f"negetive numbers: {negetive}")



nums=[5, -3, 0, 12, -8, 7]
sep(nums)

