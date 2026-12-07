#Check whether a year is a leap year
def isLeap(year):
    if (year%400==0) or (year%4==0 and year%100!=0):
        print(f"{year} is leap year")
    else:
        print(f"{year} is leap not year")

isLeap(2028)
 