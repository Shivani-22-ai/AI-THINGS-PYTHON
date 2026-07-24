s = input("Enter a string to reverse: ")
s = list(s)
for i in range(len(s)//2):
    s[i],s[len(s)-i-1] = s[len(s)-i-1],s[i]
print(f"The reversed string is: {''.join(s)}")