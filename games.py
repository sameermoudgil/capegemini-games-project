import random
def dice_game():
    print("\n Dice Game")
    input("Press Enter to roll the dice...")
    
    number = random.randint(1, 6)
    print("You rolled:", number)

def sps_game():
    print("\n✊ Stone-Paper-Scissors")
    
    choices = ["stone", "paper", "scissors"]
    user = input("Enter stone / paper / scissors: ").lower()
    
    if user not in choices:
        print("Invalid choice.")
        return
    
    computer = random.choice(choices)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a draw!")
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("Computer wins!")

while True:
    print("\nGAME MENU")
    print("1. Dice Roll Game")
    print("2. Stone-Paper-Scissors")
    print("3. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        dice_game()
    elif choice == "2":
        sps_game()
    elif choice == "3":
        print("Exiting game...")
        break
    else:
        print("Invalid choice.")