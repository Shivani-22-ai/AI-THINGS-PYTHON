s = input("Enter a password:")
l= u = s = n = 0
for i in s:
    if i.islower():
        l = 1
    if i.isupper():
        u = 1
    if i.isdigit():
        n = 1
    if i.isalpha() and i.isalnum() == False:
        s = 1
    req = 4 - (l+u+n+s)
    if req + len(s)<6:
        print("Password is weak. It needs at least", req + len(s), "characters.")
    else:
        print("Password is strong.")
    