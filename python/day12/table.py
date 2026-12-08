#Print the multiplication table of a number
def table(num):
    print(f"table of {num}")
    for i in range(1,11):
        print(i*num)

num=8
table(num)
