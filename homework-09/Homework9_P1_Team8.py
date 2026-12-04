# Homework-9

import pandas as pd

# Read in all data sets
tutors = pd.read_excel(r"C:\Users\12816\OneDrive\Desktop\MSDA\CS_5302\HW\HW9\HW-9\Tutor.xlsx")
students = pd.read_excel(r"C:\Users\12816\OneDrive\Desktop\MSDA\CS_5302\HW\HW9\HW-9\Student.xlsx")
matches = pd.read_excel(r"C:\Users\12816\OneDrive\Desktop\MSDA\CS_5302\HW\HW9\HW-9\Match_History.xlsx")

# Display first five rows of the tutors data set
print("First five rows of Tutor.xlsx:\n", 
      tutors.head())

# Display first five rows of the students data set
print("\nFirst five rows of Student.xlsx:\n", 
      students.head())

# Display first five rows of the matches data set
print("\nFirst five rows of Match_History.xlsx:\n", 
      tutors.head())

# 1.	Which tutors have a Dropped status and have achieved their certification 
# after 4/01/2018?

# Identify the records that indicate 'TutorStatus' = Dropped
print("\nThe following tutors have dropped:\n",
      tutors[tutors.TutorStatus == "Dropped"])

# Identify tutors whose "CertDate' > 4/01/2018
print("\nThe following tutors received certifications after 4/01/2018:\n", 
      tutors[tutors.CertDate > "4/01/2018"])


print("\nResults of query 1:\n", 
      tutors[(tutors.TutorStatus == "Dropped") & 
             (tutors.CertDate > "4/01/2018")])

# 2.	What is the average length of time a student stayed (or has stayed) in the 
# program? You may use the current date for ongoing tutoring. 

# Identify the length of time each student has remained in the program
print("\nThe length of days each student has remained in the program:\n", 
      matches.EndDate - matches.StartDate)

# For any record where no end date is indicated, apply today's date
print(pd.to_datetime('today'))
matches['EndDate'] = matches['EndDate'].fillna(pd.to_datetime('today'))

print("\nUpdated data set with today's date where no end date:\n", matches)

# Assign variable 'duration' to identify the lengths of time each student remained in the program
duration = matches.EndDate - matches.StartDate
print("\Results of query 2:\n",
      duration.mean())

# 3.	Identify all students who have been matched in 2018 with a tutor whose 
# status is Temp Stop.

# Merge tutors and matches data sets
students_tutors = pd.merge(tutors, matches)
print("\nMerged tutors and matches data sets:\n", tutors.head())

print("\nResults of query 3:\n", 
      students_tutors[(students_tutors.StartDate >= "2018-01-01") &
                (students_tutors.StartDate <= "2018-12-31") &
                (students_tutors.TutorStatus == "Temp Stop")])

# 4.	List the Read scores of students who were ever taught by tutors whose 
# status is Dropped.

# Identify tutors wh have a dropped status
dropped_tutors = tutors[tutors.TutorStatus == "Dropped"]
print("\nThe following tutors have a dropped status:\n:", 
      dropped_tutors)

# Merge dropped tutors data with matches using TutorID
dropped_matches = pd.merge(dropped_tutors, matches, on="TutorID")

# Merge dropped matches with students by StudentID to get the ReadScore
dropped_students = pd.merge(dropped_matches, students, on="StudentID")

print("\nResults of query 4:\n", dropped_students)

# 5. List the tutors who taught two or more students.

# Identify the student count by TutorID
tutor_student_count = matches.groupby("TutorID").StudentID.nunique()

tutor_student_count = tutor_student_count.reset_index(name="NumberOfStudents")

print("\nStudent count by tutor ID:\n:", tutor_student_count)

# Extract students >= 2 to answer the query
tutor_student_count = tutor_student_count[tutor_student_count.NumberOfStudents >= 2]
print("\nResults of query 5:\n", tutor_student_count)                                       
                                          
# 6. Display all students, their Read scores, their tutors, and tutor status.

# Merge students and matches data sets on StudentID
student_tutor = pd.merge(students, matches, on="StudentID", how="left")

# Apply integer type on Tutor ID
student_tutor["TutorID"] = student_tutor["TutorID"].astype("Int64")

# Merge student_tutor and tutors to identify TutorStatus
student_tutor = pd.merge(student_tutor,tutors[["TutorID", "TutorStatus"]],
                         on="TutorID",how="left",)
print("\nThe final data structure before answering query:\n", student_tutor)

# Select the columns for answer to query 6
student_tutor = student_tutor[["StudentID", "ReadScore", 
                               "TutorID", "TutorStatus"]]
print("\nResults of query 6:\n", student_tutor)

# 7. For each student group, list the number of tutors matched with that group.

# Merge students and matches on StudentID
group_matches = pd.merge(students[["StudentID", "StudentGroup"]],
                         matches[["StudentID", "TutorID"]],
                         on="StudentID", how="left",)

# Identify each student group and the number of tutors
group_matches = group_matches.groupby("StudentGroup").TutorID.nunique()
group_matches = group_matches.reset_index(name="NumberOfTutors")

print("\nResults of query 7:\n", group_matches)

# 8. List all active students who started in May and June.

# Identify the active students - those without an EndDate
active_matches = matches[matches.EndDate.isna()]
     
# Identify students whose start dates begin in May or June
active_may_june = active_matches[
    active_matches.StartDate.dt.month.isin([5, 6])]

active_may_june = pd.merge(active_may_june, students[
    ["StudentID", "StudentGroup", "ReadScore"]],on="StudentID")

active_may_june = active_may_june[
    ["StudentID", "StudentGroup", "ReadScore", "TutorID", "StartDate"]]

active_may_june = active_may_june[["StudentID", "StartDate"]]

print("\nResults of query 8:\n", active_may_june)

# 9. Find students who have not been tutored yet.

no_match_student = students[~students.StudentID.isin(matches.StudentID)]

print("\nResults of query 9:\n", no_match_student)

# 10. Find tutors who did not tutor any students.

no_match_tutor = tutors[~tutors.TutorID.isin(matches.TutorID)]
print("\nResults of query 10:\n", no_match_tutor)