#Homework-3 Problem-1
#Team-8
#################################################################

#Write a program that repeatedly reads numbers until the user enters "done". 
#Once "done" is entered, print out the total, count, max, and average of the 
#numbers. If the user enters anything other than a number, detect their 
#mistake using try and except, print an error message, and skip to the next 
#number.

# Initialize the count and total at zero.
# The largest number is set to None because no numbers have been entered yet.
count = 0 
total = 0
largest = None

# Continue asking the user to enter numbers until "done" is entered.
while True:
    # Display the number of the next valid entry.
    msg = "Enter number-" + str(count+1) + ": "
    user_input = input(msg)
    
    # Stop the loop when the user enters "done" in any letter case.
    if user_input.lower() == 'done':
        break
    try:
        number = float(user_input)
        
        # Add the valid number to the running total.
        total += number
        
        # Store the number if it is the first or the largest entered so far.
        if largest == None or largest < number:
            largest = number
        
        # Increase the count only after a valid number is entered.
        count += 1
    except ValueError:
        
        # Display an error and return to the beginning of the loop.
        print("Error! Please enter a number.")

# Display the summary only when at least one valid number was entered.
if count > 0:        
    print("\nSummary")
    print("===================")
    print("1/4. Total numbers entered is", "%.2f" %count)
    print("2/4. Total of these numbers is", "%.2f" %total)
    print("3/4. Average of these numbers is", "%.2f" %(total/count))
    print("4/4. Max of these numbers is", "%.2f" %largest)