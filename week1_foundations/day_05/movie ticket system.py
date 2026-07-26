age = int(input("Enter your age: "))
if age < 5:
    print("Price of the ticket is Rs. 0")
elif age < 18:
    print("Price of the ticket is Rs. 100")
elif age < 60:
    print("Price of the ticket is Rs. 200")
else:
    print("Price of the ticket is Rs. 150")