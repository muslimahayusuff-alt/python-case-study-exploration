# Homework 7 Problem 2

import numpy as np
import pandas as pd

# Read-in the titanic data set 
data = pd.read_csv(r"C:\Users\12816\HW\HW 7\titanic_traning.csv")

# Confirm the beginning of the data set
print("These are the first five rows of the data set:\n", 
      data.head())

# Confirm the end of the data set
print("\nThese are the last five rows of the data set:\n", 
      data.tail())

# Verify the data set's dimensions
print("\nThe data set's dimensions by rows and columns:", 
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
# Identifying 'pclass' data type inconsistencies
pclass_inconsistency = len(data['pclass'].unique())-3
print("\nCount of data inconsistencies for 'pclass' data type:\n",
      pclass_inconsistency)

# Identifying 'sex' data type inconsistencies
sex_inconsistency = data.loc[(data['sex'] != 'male') & 
    (data['sex'] != 'female'), 'sex'].value_counts()
print("\nCount of data inconsistencies for 'sex' data type:\n",
      sex_inconsistency)

# Identifying 'embarked' data type inconsistencies
embarked_inconsistency = data.loc[(data['embarked'] != 'C') &
    (data['embarked'] != 'S') & (data['embarked'] != 'Q'),
    'embarked'].value_counts()
print("\nCount of data inconsistencies for 'embarked' data type:\n",
      embarked_inconsistency)

# Identifying 'survived' data type inconsistencies
survived_inconsistency = len(data['survived'].unique())-2
print("\nCount of data inconsistencies for 'survived' data type:\n",
      survived_inconsistency)

# Display count of inconsistencies across data types
inconsistency = pd.Series({'ID': np.nan,
                           'pclass': pclass_inconsistency,
                           'sex': sex_inconsistency.sum(),
                           'age': np.nan,
                           'sibsp': np.nan,
                           'parch': np.nan,
                           'fare': np.nan,
                           'embarked':embarked_inconsistency.sum(),
                           'survived': survived_inconsistency})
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

# Identify the severity of the missing value problem and data inconsistency 
# problem

# Add column names to summary of data set
data_summary.columns = ['Missing Values (MV)', 'Percent of MV',
                        'Inconsistent Values (IV)', 'Percent of IV']
print("\nFinal summary of the missing values and inconsistencies:\n", 
      data_summary)

# Handle the missing values

# Display the mode of pclass
mode_pclass = data['pclass'].mode()
print("\nThe mode  for pclass data type in this data set is: ",
      mode_pclass)

# Display the median of age
median_age = data['age'].median()
print("\nThe median for age data type in this data set is: ",
      median_age)

# Display the mode of sibsp
mode_sibsp = data['sibsp'].mode()
print("\nThe mode for sibsp data type in this data set is: ",
      mode_sibsp)

# Display the mode of parch
mode_parch = data['parch'].mode()
print("\nThe mode for parch data type in this data set is: ",
      mode_parch)

# Display the median of fare
median_fare = data['fare'].median()
print("\nThe median for fare data type in this data set is: ",
      median_fare)

# Fill missing data points for data types with missing data
data.loc[:, 'pclass'] = data.loc[:, 'pclass'].fillna(mode_pclass)
data.loc[:, 'age'] = data.loc[:, 'age'].fillna(median_age)
data.loc[:, 'sibsp'] = data.loc[:, 'sibsp'].fillna(mode_sibsp)
data.loc[:, 'parch'] = data.loc[:, 'parch'].fillna(mode_parch)
data.loc[:, 'fare'] = data.loc[:, 'fare'].fillna(median_fare)
data = data.dropna(subset=['survived'])

print("\nThe frame has been updated with mode and median ")
print("data where there was no data for those data types:\n")
print(data)

# Correct the data inconsistency issue

# Identify the unique data in data type 'sex'
print("\nThe unique values entered in data type 'sex' are: \n", 
      data['sex'].unique())

# Assign all entries in data type 'sex' to lowercase 'male' or 'female'
data['sex'] = data['sex'].str.strip().str.lower()
print("\nAll entries in the 'sex' data type are now uniform as:\n", 
      data['sex'].unique())

# Identify the unique data in data type 'embarked'
print("\nThe unique values entered in data type 'embarked' are: \n", 
      data['embarked'].unique())

# Assign all entries in data type 'embarked' to uppercase 'C', 'S', or'Q'
data['embarked'] = data['embarked'].replace('Queenstown', 'Q')
print("\nAll entries in the 'embarked' data type are now uniform as:\n", 
      data['embarked'].unique())

# Display the final data set
print("\nThis is the final dataframe after cleaning:\n", 
      data)

# Store the clean data in a csv file
data.to_csv('titanic_clean.csv', index=False)