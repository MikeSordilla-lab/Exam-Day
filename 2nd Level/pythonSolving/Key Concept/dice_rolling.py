# Loop
# Ask: roll the dice
# If user enter y
# Generate two random number
# Print them
# If user enter n
# Print a thank you message
# Terminate
# Else
# Print Invalid Choice


import random

counter = 0

while True:
    choice = input("Enter (y/n) to roll the dice: ")

    if choice.lower() == 'y':
        number_dice = int(input("Enter the number of dice to generate: "))
        dice = [random.randint(1, 6) for _ in range(number_dice)]
        print(f"Dice rolled: {dice}")  # Removed unnecessary parentheses
        counter = counter + 1
    elif choice.lower() == 'n':
        print('Thank you for playing!')
        break
    else:
        print('Invalid input! Please enter "y" or "n".')
print(f"Number dice played:{counter}")