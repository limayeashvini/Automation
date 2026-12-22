# Count the digits in a number


def countDigits(num):
    count = 0
    while num > 0:
        num = num // 10
        count += 1

    print(f"number contains {count} digits")


num = 324564
countDigits(num)
