# Homework 8, Problem 1

import pandas as pd
import numpy as np
import re

# 1/2. Write code with regular expressions to display date (day, date, month 
# and year) information available in the mbox-short file.

# Read in data file
fhand = open(r"C:\Users\12816\OneDrive\Desktop\MSDA\CS_5302\HW\HW8\HW-8\mbox-short.txt")
count = 0

# Display the date according to the format indicated in the problem
print("Extracted dates formatted in 'Day, dd, Mon, Year':")
for line in fhand:
    line = line.rstrip()
    x = re.findall('[A-Z][a-z]{2}, [0-9]{2} [A-Z][a-z]{2} [0-9]{4}', line)
    if len(x) > 0:
        count = count + 1
        print(count, ":", x)
        
# 2/2. Compute frequency of each date in the document.

# Read in data file
fhand = open(r"C:\Users\12816\OneDrive\Desktop\MSDA\CS_5302\HW\HW8\HW-8\mbox-short.txt")
count = 0

# Create an empty dictionary to store each date and its frequency
freq = dict()

# Read the file one line at a time and remove white space
for line in fhand:
    line = line.rstrip()
    
# Find dates in the format: Sat, 05 Jan 2008 and display the result which is a 
# list of matching dates and the count of each unique date
    x = re.findall('[A-Z][a-z]{2}, [0-9]{2} [A-Z][a-z]{2} [0-9]{4}', line)
    if len(x) > 0:
        count = count + 1
        if str(x) not in freq:
            freq[str(x)] = 1
        else:
            freq[str(x)] = freq[str(x)] + 1

# Go through the dates and their frequencies in the dictionary
print("\nThe frequency of unique dates in this file are as follows:")
for key, val in freq.items():
    print(key, ':', val)
