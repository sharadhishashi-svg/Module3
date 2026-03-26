import random #importing random module

while True: #iterate loop 
    user = input("Enter a choice (rock, paper, scissors): ") #take input
    actions = ["rock", "paper", "scissors"]
    #using random function
    computer = random.choice(actions)
    print(f"\nYou chose {user}, computer chose {computer}.\n")  #display both outputs what is selected by you and computer


#conditions to check who won the game
    if user == computer: 
        print(f"Both players selected {user}. It's a tie!")
    elif user == "rock":
        if computer == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose.")
    elif user == "paper":
        if computer == "rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cuts paper! You lose.")
    elif user == "scissors":
        if computer == "paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")
#take input for playing again
    play_again = input("Play again? (y/n): ")
    if play_again != "y":
        break 