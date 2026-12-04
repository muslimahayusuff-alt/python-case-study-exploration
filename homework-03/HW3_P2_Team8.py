#Homework-3 Problem-2
#Team-8
##############################################################################

#Develop a set of functions to analyze Twitter data. Specifically, write a 
#program to prompt the user to enter a Twitter string. The program should 
#develop a set of functions for the following string operations: 

#Analyze a Twitter string entered by the user.
def count_words(twitter_string):
    #Return the number of words in the string.
    words = twitter_string.split()
    return len(words)

def average_characters(twitter_string):
    #Return the average number of non-space characters per word.
    words = count_words(twitter_string)
    characters = 0
    for character in twitter_string:
        if not character.isspace(): characters += 1
    if words == 0:
        return 0
    return characters / words


def count_uppercase(twitter_string):
    #Return the number of uppercase letters in the string.
    uppercase_letters = 0
    for character in twitter_string:
        if character.isupper(): uppercase_letters += 1
    return uppercase_letters

def count_lowercase(twitter_string):
    #Return the number of lowercase letters in the string.
    lowercase_letters = 0
    for character in twitter_string:
        if character.islower(): lowercase_letters += 1
    return lowercase_letters


def reverse(twitter_string):
    #Return the string in reverse order.
    reversed_string = ""
    for character in twitter_string:
        reversed_string = character + reversed_string
    return reversed_string


def string_stats(twitter_string):
    #Return the alphabet, digit, and special-character counts.
    alphabets = 0
    digits = 0
    special_characters = 0
    for character in twitter_string:
        if character.isalpha(): alphabets += 1
        elif character.isdigit(): digits += 1
        elif not character.isspace(): special_characters += 1
    return alphabets, digits, special_characters

def main():
    #Prompt for a Twitter string and display its analysis.
    twitter_string = input("Enter a tweet: ")
    alphabets, digits, special_characters = string_stats(twitter_string)

    print("Number of words:", count_words(twitter_string))
    print("Average number of characters:",
        format(average_characters(twitter_string), ".2f"),)
    print("Number of upper case letters:", count_uppercase(twitter_string))
    print("Number of lower case letters:", count_lowercase(twitter_string))
    print("Your tweet reversed:")
    print(reverse(twitter_string))
    print("Number of alphabets (a to z, and A to Z):", alphabets)
    print("Number of digits 0 to 9:", digits)
    print(        "Number of special characters (such as #, $, @):",
        special_characters,)

main()
    