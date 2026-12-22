# Find a pair with a given sum
lst1 = [1, 3, 4, 2, 6, 45]
target = 10

found = False
for i in range(len(lst1)):
    for j in range(i + 1, len(lst1)):
        if lst1[i] + lst1[j] == target:
            print(f"{lst1[i]} (index {i}) + {lst1[j]} (index {j}) = {target}")
            found = True
            break
    if found:
        break

if not found:
    print(f"No pair found with sum {target}")
