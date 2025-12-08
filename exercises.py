# Exercise 0: Example
#
# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

def print_greeting(): #how to declare in python  using hash 
    # Your code goes here. Remember to indent
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")# is it's true then print the message that is declared 

# Call the function
print_greeting()# calling the function or to call it similar to to the console.log in javascript


# Exercise 1: Vowel or Consonant
#
# Write a Python function named `check_letter` that determines if a given letter
# is a vowel or a consonant.
#
# Requirements:
# - The function should prompt the user to enter a letter (a-z or A-Z) and determine its type.
# - It should handle both uppercase and lowercase letters.
# - If the letter is a vowel (a, e, i, o, u), print: "The letter x is a vowel."
# - If the letter is a consonant, print: "The letter x is a consonant."
# - Replace 'x' with the actual letter entered by the user.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Utilize the `in` operator to check for vowels.
# - Ensure to provide feedback for non-alphabetical or invalid entries.

def check_letter():#write python function that named as it shows , this the way that wedeclare the functions in python  
    # Your control flow logic goes here
    if check_letter== "a "or "e"or "i"or "o"or "u":#if the letter is a vowel then print the message that is declared 
        print ("The letter x is a vowel")
    else:
        print ("The letter x is a consonant")


# Call the function
check_letter()
# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

def check_voting_eligibility():
    # Prompt user for their age, not their name. Validate the conversion and input.
    try:
        age = int(input("Please enter your age: "))
        if age < 0:
            print("Invalid age entered.")
            return
        voting_age = 18
        if age >= voting_age:
            print("You are old enough to vote.")
        else:
            print("You are not eligible to vote.")
    except ValueError:
        print("Invalid input. Please enter a valid number for age.")

# Call the function
check_voting_eligibility()

# Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.

def calculate_dog_years():
    # control flow logic goes here
    age=int(input("Input a dog's age"))
    if age<=0:
        print("Invalid age")
    elif age ==1: #we use elif when want it to find the true value 
       age=10
    elif age ==2:
        age=20  
    
    else:#when we want it to find the true value we are gonna use else that's the difference between the if and the else 
        age = 20 + age-2*7
        print(f"The dog age in dog years is {age}")

# Call the function
calculate_dog_years()

# Exercise 4: Weather Advice
#
# Write a Python script named `weather_advice` that provides clothing advice based on weather conditions.
#
# Requirements:
# - The script should prompt the user to enter if it is cold (yes/no).
# - Then, ask if it is raining (yes/no).
# - Use logical operators to determine clothing advice:
#   - If it is cold AND raining, print "Wear a waterproof coat."
#   - If it is cold BUT NOT raining, print "Wear a warm coat."
#   - If it is NOT cold but raining, print "Carry an umbrella."
#   - If it is NOT cold AND NOT raining, print "Wear light clothing."
#
# Hints:
# - Use logical operators (`AND`, `OR`, `NOT`) in your if statements to handle multiple conditions.

def weather_advice():
    
    cold=input("is it cold(yes/no):")
    raining=input("is it raining(Yes/No):")
    if cold=="yes" and raining=="yes":
        print("Wear a waterproof coat")
    elif cold=="yes" and raining=="no":
        print("Wear a warm coat")
    elif cold=="no" and raining=="yes":
        print("Carry an umbrella")
    else:
        print("Wear light clothing")
# Call the function
weather_advice()

# Exercise 5: What's the Season?
#
# Write a Python function named `determine_season` that figures out the season based on the entered date.
#
# Requirements:
# - The function should first prompt the user to enter the month (as three characters): "Enter the month of the year (Jan - Dec):"
# - Then, the function should prompt the user to enter the day of the month: "Enter the day of the month:"
# - Determine the current season based on the date:
#      - Dec 21 - Mar 19: Winter
#      - Mar 20 - Jun 20: Spring
#      - Jun 21 - Sep 21: Summer
#      - Sep 22 - Dec 20: Fall
# - Print the season for the entered date in the format: "<Mmm> <dd> is in <season>."
#
# Hints:
# - Use 'in' to check if a string is in a list or tuple.
# - Adjust the season based on the day of the month when needed.
# - Ensure to validate input formats and handle unexpected inputs gracefully.

def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ").strip().title()
    day_input = input("Enter the day of the month: ").strip()

    # Validate and convert day to integer
    try:
        day = int(day_input)
    except ValueError:
        print("Invalid day entered. Please enter a number for the day.")
        return

    # Convert month to number for comparison, if valid
    month_abbr_to_num = {
        'Jan': 1, 'Feb': 2, 'Mar': 3, 'Apr': 4, 'May': 5, 'Jun': 6,
        'Jul': 7, 'Aug': 8, 'Sep': 9, 'Oct': 10, 'Nov': 11, 'Dec': 12
    }

    if month not in month_abbr_to_num:
        print("Invalid month entered. Please use three-letter abbreviations like Jan, Feb, etc.")
        return

    month_num = month_abbr_to_num[month]

    if (month_num == 12 and day >= 21) or (month_num in [1, 2]) or (month_num == 3 and day <= 19):
        season = "Winter"
    elif (month_num == 3 and day >= 20) or (month_num in [4, 5]) or (month_num == 6 and day <= 20):
        season = "Spring"
    elif (month_num == 6 and day >= 21) or (month_num in [7, 8]) or (month_num == 9 and day <= 21):
        season = "Summer"
    else:
        season = "Fall"
    
    print(f"The season is {season}.")
    return season
   

# Call the function
determine_season()

# Exercise 6: Number Guessing Game
#
# Write a Python function named `guess_number` that allows a user to guess a predetermined number within a range.
#
# Requirements:
# - Set a fixed number as the target for guessing (e.g., 42).
# - Prompt the user to guess a number within a range (e.g., 1 to 100).
# - Allow the user to guess up to five times.
# - After each guess, use conditional statements with AND, OR, and NOT to give the user hints like:
#   - "Guess is too low" or "Guess is too high."
#   - "Last chance!" when they are on their fifth guess.
# - Print "Congratulations, you guessed correctly!" if they guess the number.
# - Print "Sorry, you failed to guess the number in five attempts." if they do not succeed.
#
# Hints:
# - Use a for loop with a range to limit guesses to five.
# - Use logical AND, OR, and NOT to check conditions and provide appropriate feedback.

# The original code for the guessing game had several errors:
# 1. The for-loop was written as range(1, max_attempt-1), which means with max_attempt=5, the loop only runs for attempt values 1, 2, and 3. It should allow 5 attempts.
# 2. It checked if attempt == target_number for "last chance", which conflates the attempt number and the target number—this is incorrect logic.
# 3. Indentation was inconsistent.
# 4. It did not show the "Sorry" message when the user fails to guess after 5 attempts.
# 5. No input validation: Non-integer input would crash the program.

# Here is the corrected code, with explanations on each fix included as comments:

def guess_number():
    target_number = 69  # Fixed target number.
    max_attempt = 5     # Allow 5 attempts.

    print("Welcome To The Guessing Game!")

    for attempt in range(1, max_attempt + 1):  #the attempts it will counts t
        try:
            guess = int(input(f"Attempt {attempt}: Enter your guess: "))
        except ValueError:
            print("Invalid input! Please enter an integer.")
            continue  # If input is invalid, ask again (does not consume an attempt).

        if guess == target_number:
            print("Congratulations, you guessed correctly!")
            return  # End function early if guessed correctly.
        elif guess < target_number:
            print("Your guess is too low.")
        else:
            print("Your guess is too high.")

        # Let the user know if the next attempt is their last chance.
        if attempt == max_attempt - 1:
            print("Last chance!")  # Shown after the 4th guess, before the 5th.

    # If the user reaches here, it means all attempts were used and they failed to guess.
    print("Sorry, you failed to guess the number in five attempts.")

# Fixed issues:
# - The for-loop uses the correct range.
# - The "last chance" message runs at the correct time.
# - Input validation is added so non-integers don't crash the program.
# - Indentation is consistent.
# - Displays loss message if all attempts are used.


guess_number()

# To create a function that lets the user guess a number from 1 to 100, you would follow these steps:
# 1. Define a function using `def`, giving it a descriptive name (like `guess_number`).
# 2. Decide on a target number for the user to guess (either fix a number or generate one randomly).
# 3. Set a limit on the number of attempts the user can make if desired.
# 4. Use a loop (like a `for` or `while` loop) to give the user repeated chances to guess.
# 5. Inside the loop, prompt the user to enter a guess with `input()`.
# 6. Convert the input to an integer so you can compare it with the target number.
# 7. Use conditional statements (`if`, `elif`, `else`) to check if the guess is correct, too high, or too low.
# 8. Give feedback to the user after each guess.
# 9. If the guess is correct, congratulate the user and exit the loop.
# 10. If the user runs out of attempts, show the correct answer or an appropriate message.


