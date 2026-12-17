import array as arr
ar= [12,45,7,89,23]
n=ar[0]
for i in range(len(ar)):
    if ar[i]>n:
        n=ar[i]
print(n)
