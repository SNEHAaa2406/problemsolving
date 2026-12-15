a=int(input("Enter num1:"))
b=int(input("Enter num2:"))
c=int(input("Enter num3:"))
if a>b and a>c:
    print("A is largest")
elif(b>c and b>a):
    print("b is largest")
elif(c>a and c>b):
    print("C is largest")
else:
    print("Something is wrong")
    