"""Homework 2, Problem 3: Calculate BMI and weight category.

Team 8
"""


def get_input():
    """Prompt for and return valid height and weight values."""
    while True:
        try:
            height = float(input("Enter your height in inches: "))
            weight = float(input("Enter your weight in pounds: "))
        except ValueError:
            # Both entries must be numeric before BMI can be calculated.
            print("Please enter only numbers.")
            continue

        # Height must be above zero to avoid division by zero. Weight must
        # also be above zero because zero is not a valid body weight.
        if height > 0.0 and weight > 0.0:
            return height, weight

        print("Height and weight must be greater than zero.")


def calculate_bmi(height, weight):
    """Return BMI from height in inches and weight in pounds."""
    return weight * 703 / height ** 2


def calculate_weight_category(bmi):
    """Return the weight category associated with a BMI value."""
    if bmi < 18.5:
        return "underweight"
    if bmi <= 25.0:
        return "optimal weight"
    return "overweight"


def main():
    """Collect input, calculate BMI, and display the result."""
    height, weight = get_input()
    bmi = calculate_bmi(height, weight)
    category = calculate_weight_category(bmi)

    print(f"Your BMI is {bmi:.2f}.")
    print(f"Your weight category is {category}.")


main()
