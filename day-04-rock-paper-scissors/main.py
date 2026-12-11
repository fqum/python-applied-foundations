# The Final project of day 04
import random 

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''
paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''
scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

choose = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors. "))

if choose >= 3 or choose < 0:
    print("Invalid Input! Zooooot")
else:
    choices = [rock, paper, scissors] 
    computer_choice = random.randint(0, 2)
    print(f"Computer choice: {choices[computer_choice]}")

    if choose == 0:
        print(f"Your choice: {rock}")
    elif choose == 1:
        print(f"Your choice: {paper}")
    elif choose == 2:
        print(f"Your choice: {scissors}")

    # The first probability of Rock
    if computer_choice == 0 and choose == 0:
        print("Draw")
    elif computer_choice == 0 and choose == 1:
        print("You win")
    elif computer_choice == 0 and choose == 2:
        print("You lose")

    # The first probability of Paper
    elif computer_choice == 1 and choose == 0:
        print("You lose")
    elif computer_choice == 1 and choose == 2:
        print("You win")
    elif computer_choice == 1 and choose == 1:
        print("Draw")

    # The first probability of Scissors
    elif computer_choice == 2 and choose == 0:
        print("You win")
    elif computer_choice == 2 and choose == 1:
        print("You lose")
    elif computer_choice == 2 and choose == 2:
        print("Draw")