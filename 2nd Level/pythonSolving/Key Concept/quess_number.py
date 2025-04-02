# Generate a random number
# Loop
    # Ask the user to make a guess
    # if not a valid number
    #   print an error
    # If number < guess
    # print too low
    # If number > guess
    #   print too high
    # else
    #   print well done

import random

random_number = random.randint(1,100)

while True:
    try:
        guess_number = int(input("Enter a number to guess between 1 to 100: "))

        if guess_number < random_number:
            print("Too low!")
        elif guess_number > random_number:
            print("Too High!")
        else:
            print("Congratulation !, You've Guess the number right🎉")
            break
    except  ValueError:
        print("Please enter a valid number")
