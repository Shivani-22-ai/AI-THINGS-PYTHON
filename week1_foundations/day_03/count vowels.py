s = input("Enter a string: ").lower()
c = 0
for i in s:
    if i in 'aeiou':
        c += 1
print(f"The number of vowels in the string is: {c}")