import array as arr
a = [12,5,8,7,10,3]
even=0
odd=0
for i in range (len(a)):
    if a[i]%2==0:
        even=even+1
    else:
        odd=odd+1
print("Even",even,"odd",odd)