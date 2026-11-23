# Remove duplicates while keeping order


def remdupl(lst1):
    counted = []
    for i in lst1:
        if i not in counted:
            counted.append(i)
    return counted


lst1 = [4, 2, 4, 1, 2, 9, 1]
print(f"list after removing duplicates:- {remdupl(lst1)}")
