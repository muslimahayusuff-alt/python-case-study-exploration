#Homework-3 Problem-3
#Team-8
##############################################################################

#A Personal Fitness Tracker is a wearable device that tracks your physical 
#activity, calories burned, heart rate, sleeping patterns, and so on. One 
#common physical activity that most of these devices track is the number of 
#steps you take each day. You will find a file named steps.txt in this folder. 
#The steps.txt file contains the number of steps a person has taken each day 
#for a year. There are 365 lines in the file, and each line contains the number 
#of steps taken during a day. (The first line is the number of steps taken on 
#January 1st, the second line is the number of steps taken on January 2nd, and 
#so forth.) Write a program that reads the file [10 points], then displays the 
#average, minimum, and maximum number of steps taken for each month 
#[10 + 5 + 5 points]. The data is from a year that was not a leap year, so 
#February has 28 days. Display the output in a tabular format.


#Display monthly statistics for daily step counts.
def read_steps(file_name):
    #Read and return the daily step counts from a file.
    steps = []
    with open(file_name, "r", encoding="utf-8") as steps_file:
        for line in steps_file: steps.append(int(line.strip()))
    return steps


def display_monthly_stats(steps):
    #Display the average, minimum, and maximum for each month.
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    starting_day = 0
    print("Month Average  Minimum Maximum")
    print("================================")
    for month in range(12):
        ending_day = starting_day + days_in_month[month]
        monthly_steps = steps[starting_day:ending_day]
        average_steps = sum(monthly_steps) / len(monthly_steps)
        minimum_steps = min(monthly_steps)
        maximum_steps = max(monthly_steps)
        print(f"{month + 1:<5}" f"{average_steps:>8.2f}" f"{minimum_steps:>9}"
            f"{maximum_steps:>8}")
        starting_day = ending_day

def main():
    #Read steps.txt and display the monthly statistics.
    file_name = "steps.txt"
    try:
        steps = read_steps(file_name)
        if len(steps) != 365:
            print("The steps.txt file must contain 365 daily step counts.")
        else:
            display_monthly_stats(steps)
    except FileNotFoundError:
        print("File cannot be opened:", file_name)
    except ValueError:
        print("The file contains a value that is not a whole number.")

main()
