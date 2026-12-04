# Homework 7 Problem 1

import numpy as np
import pandas as pd

#Read in data set
data = pd.read_csv("BabyDataset.csv")

# Confirm the beginning of the data set
print("These are the first five rows of BabyDataset:\n", 
      data.head())

# Confirm the end of the data set
print("\nThese are the last five rows of BabyDataset:\n", 
      data.tail())

# Verify the data set's dimensions
print("\nBabyDataset's dimensions by rows and columns:", 
      data.shape)

# Generate a summary of the data set

# 1. Identify and display missing values
missing_values = data.isnull().sum()
print("\nCount of missing data values:\n", 
      missing_values)

missing_values_percentage = missing_values/len(data)*100
print("\nMissing data values percentages:\n",
      missing_values_percentage)

# 2. Inconsistent values
# Identifying 'Country' data type inconsistencies
Country_inconsistency = len(data['Country'].unique())-3
print("\nCount of data inconsistencies for Country data type:\n",
      Country_inconsistency)

# Identifying 'Purchased' data type inconsistencies
Purchased_inconsistency = len(data['Purchased'].unique())-2
print("\nCount of data inconsistencies for Purchased data type:\n",
      Purchased_inconsistency)

# Display count of inconsistencies across data types
inconsistency = pd.Series({'Country': Country_inconsistency,
                           'Age': np.nan,
                           'Salary': np.nan,
                           'Purchased': Purchased_inconsistency})
print("\nThe number of inconsistencies across all data types:\n", 
      inconsistency)

# Display percentage of inconsistencies across data types
inconsistency_percentage = inconsistency/len(data)*100
print("\nThe percentage of inconsistencies across all data types:\n", 
      inconsistency_percentage)

# Display a summary of the data set
data_summary = pd.concat([missing_values, missing_values_percentage,
           inconsistency, inconsistency_percentage], axis = 1)
print("\nFollowing is a summary of the missing values and inconsistencies:\n", 
      data_summary)

# Add column names to summary of data set
data_summary.columns = ['Missing Values (MV)', 'Percent of MV',
                        'Inconsistent Values (IV)', 'Percent of IV']
print("\nFinal summary of the missing values and inconsistencies:\n", 
      data_summary)

# Handle the missing values

# Display the mean age
mean_age = data['Age'].mean()
print("\nThe mean age for this data set is: ",
      mean_age)

# Display the median salary
median_salary = data['Salary'].median()
print("\nThe median salary for this data set is: ", 
      median_salary)

# Fill missing data points for 'Age' and 'Salary'
data.loc[:, 'Age'] = data.loc[:, 'Age'].fillna(mean_age)
data.loc[:, 'Salary'] = data.loc[:, 'Salary'].fillna(median_salary)

print("\nThe frame has been updated with mean age and median")
print("salary where there was no data for those data types:\n")
print(data)

# Format data type 'Purchased' to have uniform entries of 'Yes' or 'No'
data.loc[0, 'Purchased'][0]

for i in range(len(data)):
    if data.loc[i, 'Purchased'][0] == 'N' or data.loc[i, 'Purchased'][0] == 'n':
        data.loc[i, 'Purchased'] = 'No'
    else:
        data.loc[i, 'Purchased'] = 'Yes'

# Display final data frame
print("\nThis is the final dataframe after cleaning:\n", 
      data)
