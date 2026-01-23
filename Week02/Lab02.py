import random


choices = "Rock", "Paper", "Scissors"


playerChoice = int(input("Cholose a number  betweden the following list: 1-Rock, 2-Paper, 3-Scissors: "))

# input check
if playerChoice < 1 or playerChoice > 3:
    print("Invalid choice! Please choose a number between 1 and 3.")
else:
    computerChoice = random.randint(1, 3)


    if playerChoice == computerChoice:
        print("It's a tie!")
    elif (playerChoice == 1 and computerChoice == 3):
        print("Rock crushes Scissors! You win!")
    elif (playerChoice == 2 and computerChoice == 1):
        print("Paper covers Rock! You win!")
    elif (playerChoice == 3 and computerChoice == 2):
        print("Scissors cut Paper! You win!")
    else:
        print("Computer wins!")