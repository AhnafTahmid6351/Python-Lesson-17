import random
while True:
    user_action = input("Enter a choice(rock,paper,scissor):")
    possible_action= ["rock", "paper", "scissor"]
    computer_action = random.choice(possible_action)
    print(f"\nYou chose {user_action}, computer chose {computer_action}.\n")
    if user_action == computer_action:
        print(f"both players selected {user_action}. it's a tie")
    elif user_action == "rock":
        if computer_action == "scissor":
            print("Rock smashes scissor! You win")
        else:
            print("Paper covers rock! you lose")
    elif user_action == "paper":
        if computer_action == "rock":
            print("Paper covers rock! You win")
        else:
            print("scissor cuts paper! you lose")
    elif user_action == "scissor":
        if computer_action == "paper":
            print("Scissor cuts rock! You win")
        else:
            print("Rock smashes scissor! you lose")
    play_again = input("Play again? (y/n)")
    if play_again != "y":
        break