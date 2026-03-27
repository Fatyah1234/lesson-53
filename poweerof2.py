def power(number):
    if (number==0):
        return 0
    if ((number& (~(number-1)))== number):
        return 1
    return 0
number=int(input("enter the number:"))
if(power(number)):
    print("the number is power of 2")
else:
    print("the number is not a power of 2")