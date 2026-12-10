# The Final project of day 03
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
side = input("You're at a crossroad. Where do you want to go?" \
"\nType 'left' or 'right': ").lower()

if side == "left":
    gide = input("You've come to a lake. There is an island in the middle of the lake." \
    "\nType 'wait' to wait for a boat. Type 'swim' to swim across: ").lower()

    if gide == "wait":
        door = input("You arrive at the island unharmed." \
        "\nThere is a house with 3 doors: one red, one yellow, and one blue." \
        "\nWhich colour do you choose? ").lower()

        if door == "yellow":
            print("You found the treasure! You win!")
        elif door == "red":
            print("It's a room full of fire. Game Over.")
        else:
            print("You enter a room of beasts. Game Over.")

    else:
        print("You get attacked by an angry trout. Game Over.")

else:
    print("You fall into a hole. You lose.")