import random

ROCK = 'r'
PAPER = 'p'
SCISSOR = 's'
emoji = {ROCK:'🪨',PAPER:'📃',SCISSOR:'✂️'}
choice = tuple(emoji.keys())

def get_user_choice():
    while True:
        user_choice = input("Enter a choice Rock, Paper, and Scissor (r/p/s): ").lower()
        if user_choice in choice:
            return user_choice
        else:
            print("Enter a Valid Choice!")
            continue

def display_choice(user_choice, computer_choice):
    print(f"You choose {emoji[user_choice]}")
    print(f"Computer choose {emoji[computer_choice]}")

def determine_winner(user_choice, computer_choice):
    if ((user_choice == ROCK and computer_choice == SCISSOR) or
        (user_choice == PAPER and computer_choice == ROCK) or
        (user_choice == SCISSOR and computer_choice == PAPER)):
            print("You Win!")
    else:
        print("You Lose!")

def play_game():
    while True:

        user_choice = get_user_choice()

        computer_choice = random.choice(choice)

        display_choice(user_choice, computer_choice)

        determine_winner(user_choice, computer_choice)


        should_continue = input("Do you want to continue (y/n): ").lower()
        if should_continue != 'y':
            print("Thank you for playing")
            break

play_game()
