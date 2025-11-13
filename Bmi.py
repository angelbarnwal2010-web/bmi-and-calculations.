#/m**2 weight in kg and height in metres


print("welcome to BMI calculator")

weight= int(input("Enter your weight"))

height= float(input("Enter your metres"))

bmi= weight/(height**2)

if bmi <18.5:
    print ("you are underweight")
elif bmi<25:
    print("print you are healthy as the weight is normal")
elif bmi<30:
    print("print you are overweight")
elif bmi<40:
    print("you are obese")