# Generated from: HW4_P1_Team8.ipynb
# Converted at: 2026-10-03T22:30:40.699Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

# Homework_4 Problem_1
# Team_8
# ################################################################


# The file USPopulation.txt contains the midyear population of the United States, in thousands, during the years 1950 through 1990. The first line in the file contains the population for 1950, the second line contains the population for 1951, and so forth.


"""Calculate annual U.S. population changes from 1950 through 1990."""
#Read the population values, which are measured in thousands.
populations = []
with open("USPopulation.txt", "r", encoding="utf-8") as population_file:
    for line in population_file:
        populations.append(int(line.strip()))

#Each change represents the increase from the previous year.
annual_changes = []
for index in range(1, len(populations)):
    change = populations[index] - populations[index - 1]
    annual_changes.append(change)

#There are 40 annual changes between the 41 population values.
average_change = sum(annual_changes) / len(annual_changes)
greatest_increase = max(annual_changes)
smallest_increase = min(annual_changes)

#Index 0 in annual_changes corresponds to the change ending in 1951.
greatest_year = 1951 + annual_changes.index(greatest_increase)
smallest_year = 1951 + annual_changes.index(smallest_increase)

print(f"Average annual change: {average_change:,.3f} thousand people")
print(f"Year with greatest increase: {greatest_year}")
print(f"Greatest increase: {greatest_increase:,} thousand people")
print(f"Year with smallest increase: {smallest_year}")
print(f"Smallest increase: {smallest_increase:,} thousand people")