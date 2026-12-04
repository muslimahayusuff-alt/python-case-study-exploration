#Homework 6
#Problem 1
#Team 8

#This is a binary classification problem, where the goal is to classify each 
#passenger of the Titanic ship into the survived (1) or not survived (0) 
#groups. The training and test datasets are available. Your task is to develop 
#OneR models (from the training set) to predict which passengers (in the test 
#set) survived the tragedy.  

import numpy as np
import pandas as pd

#1.	Read-in the training and test sets

# Define the path to Excel file
file_path_train = r"C:\Users\12816\OneDrive\Desktop\MSDA\CS_5302\HW\HW6\
    titanic_training.xlsx"
file_path_test = r"C:\Users\12816\OneDrive\Desktop\MSDA\CS_5302\HW\HW6\
    titanic_test.xlsx"

# Read the two Excel files from the same folder as this Python script.
training = pd.read_excel(file_path_train)
test = pd.read_excel(file_path_test)
output_file = "titanic_test_predictions.xlsx"

#Display and confirm correct data structure by comparing against the excel file
print("First five rows of data:")
print(training.head())

#Display and confirm correct data structure by comparing against the excel file
print("\nLast five rows of data:")
print(training.tail())

#Inspect and confirm correct data structure
print("\nData shape (rows, columns)")
print(training.shape)

#Display and confirm correct data structure by comparing against the excel file
print("\nFirst five rows of data:")
print(test.head())

#Display and confirm correct data structure by comparing against the excel file
print("\nLast five rows of data:")
print(test.tail())

#Inspect and confirm correct data structure
print("\nData shape (rows, columns)")
print(test.shape)

#2.	Construct a machine learning model using OneR for each of the following 
#features: gender, pclass, sibsp, parch, embarked

# These are the five features required by the homework
features = ["gender", "pclass", "sibsp", "parch", "embarked"]
target = "survived"
id_column = "ID"
default_class = training[target].mode()[0]

# Use the most common training label if a test value was not in training
default_class = training[target].mode()[0]

#3.	For each feature, predict class label (survived or not survived) for every 
#passenger in the test set. 

#Creating the rules for each feature
rules = {}

for feature in features:
    rule = {}
    training_values = training[feature].fillna("Missing")

    for value in training_values.unique():
        rows_for_value = training[training_values == value]
        class_counts = rows_for_value[target].value_counts()
        rule[value] = class_counts.idxmax()

    rules[feature] = rule
    print("\nOneR rule for", feature, ":", rule)

#Apply each feature's rule to all passengers in the test file
predictions = {}

for feature in features:
    feature_predictions = []
    test_values = test[feature].fillna("Missing")

    for value in test_values:
        if value in rules[feature]:
            prediction = rules[feature][value]
        else:
            prediction = default_class

        feature_predictions.append(prediction)

    predictions[feature] = feature_predictions

predictions["gender"][:5]

#4.	For each feature, store the passenger IDs and class labels in the 
#appropriate worksheet (e.g., Gender_Based_Prediction for gender based OneR) 
#of the attached output file (titanic_test_predictions.xlsx). 

#Save each feature's passenger IDs and predicted survival labels to a sheet.
worksheet_names = {"gender": "Gender_Based_Prediction",
    "pclass": "Pclass_Based_Prediction",
    "sibsp": "SibSp_Based_Prediction",
    "parch": "Parch_Based_Prediction",
    "embarked": "Embarked_Based_Prediction",}

#Create the output file
with pd.ExcelWriter(output_file) as writer:
    for feature in features:
        output = pd.DataFrame({"ID": test[id_column],
                "Predicted_Survived": predictions[feature],})
        output.to_excel(writer,sheet_name=worksheet_names[feature],
            index=False,)

print("\nPredictions saved in", output_file)

# The test file has to contain actual survival labels to calculate accuracy.
if target in test.columns and test[target].notna().all():
    for feature in features:
        correct_predictions = np.sum(
            np.array(predictions[feature]) == test[target].to_numpy()
        )
        success_rate = correct_predictions / len(test)
        print("\nfeature:", feature, "\nsuccess rate:", success_rate)
