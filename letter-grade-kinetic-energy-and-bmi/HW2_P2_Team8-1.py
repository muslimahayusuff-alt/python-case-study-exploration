"""Homework 2, Problem 2: Calculate an object's kinetic energy.

Team 8
"""


def get_nonnegative_number(prompt):
    """Prompt until the user enters a number that is not negative."""
    while True:
        try:
            number = float(input(prompt))
        except ValueError:
            # The input must be numeric before it can be used in a formula.
            print("Please enter only numbers.")
            continue

        if number >= 0.0:
            return number

        print("Please enter a number that is zero or greater.")


def kinetic_energy(mass, velocity):
    """Return kinetic energy using KE = 1/2 * mass * velocity squared."""
    return 0.5 * mass * velocity ** 2


def main():
    """Get mass and velocity, then display the kinetic energy."""
    mass = get_nonnegative_number("Enter the mass in kilograms: ")
    velocity = get_nonnegative_number(
        "Enter the velocity in meters per second: "
    )

    energy = kinetic_energy(mass, velocity)
    print(f"Kinetic energy: {energy:.2f} joules")


main()
