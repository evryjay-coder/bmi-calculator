# BMI Calculator

A command-line BMI (Body Mass Index) calculator built in Python. Takes a person's weight and height, calculates their BMI, and reports which health category it falls into.

## How to play

Run the script and enter your details when prompted:

```
python bmi_calculator.py
```


Enter your weight in kilograms and height in meters. The program calculates your BMI and tells you whether it falls into the Underweight, Normal weight, Overweight, or Obese range.

## Concepts used

- Functions with parameters and `return` values
- Separate functions for calculation vs. classification (`calculate_bmi` and `get_bmi_category`)
- `if` / `elif` / `else` to determine which category a value falls into
- `float()` to convert user input for decimal math
- f-string formatting (`:.1f`) to control decimal display

## Example

```
What is your weight in kg? 70

What is your height in meters? 1.75

Your BMI is 22.9, which is considered Normal Weight.
```
