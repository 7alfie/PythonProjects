import random


print("Welcome to the rock paper scissors game")
score = 0


player = str(input("Enter your choice, r for rock, p for paper, or s for scissors "))

choice = ('r', 'p', 's')

computer = random.choice(choice)

if player == computer:
    print("Tie")
    
elif player == 'r' and computer == 's':
    print("Player won")
    score +=1
elif player == 's' and computer == 'p':
    print("Player won")
    score +=1
elif player == 'p' and computer == 'r':
    print("Player won")
    score += 1
else:
    print("Computer won")
    
    
print(f"You played {player} and the computer played {computer}")

print(f"Your score is {score}")