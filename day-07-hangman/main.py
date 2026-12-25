import random
import hangman_words
import hangman_art

print(hangman_art.BANNER)
chosen_word = random.choice(hangman_words.word_list)
#print(chosen_word) 
#if you want to see the random word remove the {#} before the print(chosen_word) 

placeholder = ""

world_length = len(chosen_word)
for position in range(world_length) :
    placeholder += "_"


game_over = False 
correct_letters = []
lives = 6 
stage_index = 0 
guessed_letters = [] 
current_display = placeholder

while not game_over :
    
    display = ""
    guess = input(f"Word to guess:{current_display}\nGuess a letter: ").lower()

    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. Try a different letter.")
        print(f"****************************{lives}/6 LIVES LEFT****************************")
        continue

    guessed_letters.append(guess)



    for letter in chosen_word :
        if letter == guess :
            display += letter
            correct_letters.append(letter)
        
        elif letter in correct_letters:
            display += letter
        else :
            display += "_"

    current_display = display

    if guess in chosen_word :
        print("Correct Guessing")
        print(f"Word to guess:{display}")
        print(f"****************************{lives}/6 LIVES LEFT****************************")
        print(hangman_art.stages[stage_index])  
    

    if "_" not in display :
        game_over = True
        print("You win ")



        
    if guess not in chosen_word :
        lives -= 1 
        print(f"You guessed: {guess} , that's not in the word. You lose a life.") 
        print(hangman_art.stages[stage_index + 1])
        stage_index = stage_index + 1
        print(f"****************************{lives}/6 LIVES LEFT****************************")
    
    if lives == 0 :
            game_over = True
            print(f"You lose! The word was: {chosen_word}")


# python3 /home/furas/handisha/hangman_game/main.py