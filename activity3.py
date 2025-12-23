height = float(input("Enter your height in cms: "))
weight = float(input("ENter your weight in kgs: "))
bmi=weight/(height/100)**2
if bmi<=18.4:
    print("You are underweight")
elif bmi<=24.9:
    print("You are healthy")
elif bmi<=34.9:
    print("You are severly overweight")
elif bmi<39.9:
    print("You are obese")
else:
    print("You are severly obese")