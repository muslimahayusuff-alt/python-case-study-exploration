#Homework 6
#Problem 1
#Team 8

#Read the iris data in a Pandas DataFrame from the following URL and perform 
#the standard descriptive statistics on the features:

import numpy as np
import pandas as pd

url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
iris = pd.read_csv(url, header=None) #Read data into notebook

#Inspect and onfirm correct data structure by comparing against the text file
print("First five rows of data:")
print(iris.head())
print("\nLast five rows of data:")
print(iris.tail())
print("\nData shape (rows, columns)")
print(iris.shape)

#Assign column names to columns
iris.columns = ['sepal length', 'sepal width', 'petal length', 'petal width', 
                'class']

#Display first five lines of data to confirm column names are assigned
print("\nThis confirms the column names are now assigned:")
print(iris.head())

#1.	Mean, standard deviation, and median of Sepal Length.
#2.	Mean, standard deviation, and median of Sepal Width.
#3.	Mean, standard deviation, and median of Petal Length.
#4.	Mean, standard deviation, and median of Petal Width.

iris_mean = iris.iloc[:,0:4].mean()
iris_std = iris.iloc[:,0:4].std()
iris_median = iris.iloc[:,0:4].median()

col_num = 0
feature_names = ["Sepal Length", "Sepal Width", "Petal Length", "Petal Width"]

print("\nOverall measurement summaries:")
for i in range (0,4):
    print(feature_names[i], "(Mean \u00B1 Std):",
      "%0.2f" %iris_mean.iloc[i],
      "\u00B1 "
      "%0.2f" %iris_std.iloc[i],
      "cms")

for i in range (0,4):
    print(feature_names[i], "(Median):",
      "%0.2f" %iris_median.iloc[i])

#5.	Frequency of each class
print("\nFrequency of each class:")
print(pd.DataFrame(iris.iloc[:,4].value_counts()))

#6.	Repeat item #1 to 4, grouped by each class

#Creates three slices by class
grouped = iris.groupby("class")

#Generate the mean of each feature by class
iris_grouped_mean = grouped.mean()

#Generate the standard deviation of each feature by class
iris_grouped_std = grouped.std()

#Generate the median of each feature by class
iris_grouped_median = grouped.median()

#Display the mean of each feature by class
print("\nMean of each measurement by class:")
print(iris_grouped_mean) 

#Display the standard deviation of each feature by class
print("\nStandard deviation of each measurement by class:")
print(iris_grouped_std)

#Display the median of each feature by class
print("\nMedian of each measurement by class:")
print(iris_grouped_median)

#Determine the correct output by the location
print("\nDetermine the correct output by location:")
print(iris_grouped_mean.iloc[0,0])



