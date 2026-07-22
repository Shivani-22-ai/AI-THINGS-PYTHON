w = float(input("Enter weight in kg: "))
h = float(input("Enter height in meters: "))
gender = input("Enter your gender (M/F): ")
bmi = w/(h**2)
print(f"Your BMI is: {bmi:.2f}")
if gender == 'M':
    if bmi < 18.5:
        print("You are underweight.")
    elif 18.5 <= bmi < 24.9:
        print("You have a normal weight.")
    elif 25 <= bmi < 29.9:
        print("You are overweight.")
    else:
        print("You are obese.")
elif gender == 'F':
    if bmi < 18.5:
        print("You are underweight.")
    elif 18.5 <= bmi < 24.9:
        print("You have a normal weight.")
    elif 25 <= bmi < 29.9:
        print("You are overweight.")
    else:
        print("You are obese.")
