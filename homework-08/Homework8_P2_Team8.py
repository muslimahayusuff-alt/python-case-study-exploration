# Homework 8, Problem 2

import pandas as pd
import pandas as pd
import matplotlib.pyplot as plt

# You are hired by City of Houston to analyze presence of E.coli bacteria in 
# the city’s waterways. You are asked to preform data analysis to accomplish 
# three specific goals

# Read in data file
data = pd.read_excel(r"C:\Users\12816\HW\HW 8\Ecoli Data.xlsx")

# Confirm data accuracy and dimensions
print("The first five rows of data:\n", data.head())
print("\nThe last five rows of data:\n",data.tail())
print("\nRows and columns:\n", data.shape)

# 1)	Compute average amount of E.coli per year in Houston waterways. Plot a bar 
#graph in which x-axis is years (2013-2016) and y-axis is E.coli amount.

# Parse the year from the 'Date Collected' column
data["Year"] = data["Date Collected"].dt.year

yearly_avg = data.groupby("Year")["E.coli"].mean()

print("The average amount of E.coli for each year:\n")
print(yearly_avg.round(2))

# Plot the bar graph displaying the average amount of E.coli per annually

yearly_avg.plot.bar(title="Average E. coli by Year", 
                    ylabel="E. coli Amount", 
                    rot=0)
plt.show()

# 2)	Compute average amount of E.coli per month in Houston waterways. Plot 
# a bar graph in which x-axis is months (Jan-Dec) and y-axis is E.coli amount. 
# Each month is aggregated over the years.

# Parse the month from the 'Date Collected' column
data["Month"] = data["Date Collected"].dt.month

# Group the data by month number and calculate the average E. coli amount.
monthly_avg = data.groupby("Month")["E.coli"].mean()

# Replace month numbers with month abbreviations for the chart labels.
month_names = {1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr",
               5: "May", 6: "Jun", 7: "Jul", 8: "Aug",
               9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"}

monthly_avg.index = monthly_avg.index.map(month_names)

print("\nAverage E. coli amount by month:\n")
print(monthly_avg.round(2))

# Plot the bar graph displaying the average amount of E.coli per month
monthly_avg.plot.bar(title = 'Average E. coli by Month', 
                    ylabel = 'E. coli Amount', 
                    rot = 0)
plt.show()

# 3)	Show correlations between E.coli and chemical factors such as water PH 
# level, dissolved oxygen, specific conductance, etc.

# Determine the chemical factors used to show correlation with E.coli
chem_factors = ["Water Temp", "Transparency", "Specific Conductance",
                "Dissolved Oxygen", "PH", "Salinity", "Residue",
                "Ammonia Nitrogen", "Nitrate Nitrogen", "Nitrogen",
                "Phosphorous", "Chloride", "Sulfate"]

# Calculate and sort the correlation between E. coli and each water-quality factor
corr_data = data[["E.coli"] + chem_factors]
ecoli_corr = corr_data.corr()["E.coli"].drop("E.coli")
ecoli_corr = ecoli_corr.sort_values()

print("\nCorrelation with E. coli:", ecoli_corr.round(3))

# Plot a bar graph displaying correlations between E.coli and chemical factors
ecoli_corr.plot.barh(title = 'Correlation of Chemical Factors with E. coli', 
                     ylabel = 'Chemical Factor')
plt.show()



