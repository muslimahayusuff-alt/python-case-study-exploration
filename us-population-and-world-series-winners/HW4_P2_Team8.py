# Generated from: HW4_P2_Team8.ipynb
# Converted at: 2026-10-03T22:30:54.128Z
# Next step (optional): refactor into modules & generate tests with RunCell
# Quick start: pip install runcell

# Homework_4 Problem_2
# Team_8
# ################################################################


# A text file (WorldSeriesWinners.txt) on the World Series winning teams is available in the homework folder. This file contains a chronological list of the World Series winning teams from 1903 through 2009. The first line in the file is the name of the team that won in 1903, and the last line is the name of the team that won in 2009. Note the World Series was not played in 1904 and 1994.


"""Display World Series winning years, win counts, and star bars."""
#Map each team name to a list of its winning years.
winning_years = {}
year = 1903

with open("WorldSeriesWinners.txt", "r", encoding="utf-8") as winners_file:
    for line in winners_file:
        team = line.strip()

        # These years had no World Series and no entry in the file.
        if year == 1904 or year == 1994:
            year += 1

        if team not in winning_years:
            winning_years[team] = []

        winning_years[team].append(year)
        year += 1

#Display teams alphabetically with their lists of winning years.
print("-" * 75)
print(f"{'Team:':<32}Win Years")
print("-" * 75)
for team in sorted(winning_years):
    label = team + ":"
    print(f"{label:<32}{winning_years[team]}")

# Build a second dictionary containing the number of wins per team.
win_counts = {}
for team in winning_years:
    win_counts[team] = len(winning_years[team])


def get_win_count(team):
    """Return a team's win count for sorting."""
    return win_counts[team]


#Sort from most wins to fewest wins, as in the sample output.
sorted_teams = sorted(win_counts, key=get_win_count, reverse=True)

print()
print("-" * 75)
print(f"{'Team:':<32}Total Wins")
print("-" * 75)
for team in sorted_teams:
    label = team + ":"
    print(f"{label:<32}{win_counts[team]}")

#Print a text bar graph: each star represents exactly one win.
print()
print("-" * 75)
print(f"{'Team:':<32}Total Wins Bar Graph")
print("-" * 75)
for team in sorted_teams:
    wins = win_counts[team]
    label = f"{team}({wins}):"
    print(f"{label:<32}{'*' * wins}")