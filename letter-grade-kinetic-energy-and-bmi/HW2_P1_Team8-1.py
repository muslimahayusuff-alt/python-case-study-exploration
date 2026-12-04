"""Homework 2, Problem 1: Calculate a letter grade from a score.

Team 8
"""


def validate_input():
    """Prompt for a score and return it when it is valid."""
    while True:
        try:
            score = float(
                input("Enter a score between 0.0 and 100.0: ")
            )
        except ValueError:
            # A ValueError occurs when the entry cannot become a float.
            print("Please enter only numbers.")
            continue

        if 0.0 <= score <= 100.0:
            return score

        print("Score should be between 0.0 and 100.0.")


def calculate_grade(score):
    """Return the letter grade associated with a numeric score."""
    if score >= 90.0:
        return "A"
    if score >= 80.0:
        return "B"
    if score >= 70.0:
        return "C"
    if score >= 60.0:
        return "D"
    return "F"


def main():
    """Get a valid score, calculate its grade, and display it."""
    score = validate_input()
    course_grade = calculate_grade(score)
    print(f"{course_grade} Grade")


main()
