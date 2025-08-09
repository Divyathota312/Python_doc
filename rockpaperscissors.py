import random

options=["rock","paper","scissors"]
running=True

while running:
    player=None
    computer=random.choice(options)
    
    while player not in options:
        player=input("enter a choice(rock , paper , scissors):")
        
    print(f"player:{player}")
    print(f"computer:{computer}")
    if player == computer:
        print("its tie!!!")
    elif player == "rock" and computer == "scissors":
        print("YOU WIN!!!")
    elif player == "scissors" and computer == "paper":
        print("YOU WIN!!!")
    elif player == "paper" and computer == "rock":
        print("YOU WIN!!!")
    else:
        print("you lose")  
        
    # play_again=input("play again?(Y/N):").lower()
    # if not play_again=="y":
    #     running=False
    
    # OR
    if not input("play again?(Y/N):").lower()=="y":
        running=False

print("thanks for playing")
