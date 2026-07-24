s = input("Enter a string to check: ")
s = s.replace(" ", "").lower()
if s == s[::-1]:
    print("String is a palindrome")
else:
    print("String is not a palindrome")