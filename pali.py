# Check whether a string is palindrome
wo="sakshi"
rev=""
for ch in wo:
    rev=ch+rev
if rev==wo:
    print("Palindrome")
else:
    print("Not a palindrome")