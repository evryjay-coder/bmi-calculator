def calculate_bmi(weight, height):
    return weight / (height ** 2)
def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi >= 18.5 and bmi <= 24.9:
        return "Normal Weight"
    elif bmi >= 25 and bmi <= 29.9:
        return "Overweight"
    else:
        return "Obese"

weight = float(input("What is your weight in kg? "))
height = float(input("What is your height in meters? "))

bmi = calculate_bmi(weight, height)
category = get_bmi_category(bmi)

print(f"Your BMI is {bmi:.1f}, which is considered {category}.")
