# [Patrick Cardinalli]
# [CIS261]
# Lab: Guessing Game

import random

def display_heading():
    
    print(f"Guess the Number")
    # Hint: Look at the sample output to see the exact message
    pass


def play_game(limit):
    
    # Generate a random number between 1 and limit
    secret_number = random.randint(1, limit)
    
    # Display the range message
    print(f"I'm thinking of a number from 1 to {limit}")
    # Initialize a counter for number of tries
    tries = 0
    
    # Guessing loop - continues until user guesses correctly
    while True:
        # Prompt user for their guess
        user_guess = int(input("Your guess: "))
        # Increment the tries counter
        tries += 1
        # Compare guess to the random number and provide feedback
        if user_guess == secret_number:
            # Display success message with number of tries
            print(f"You guessed it in {tries} tries.")
            break
        elif user_guess > secret_number:
             print(f"Too high.") 
            
        else:
            print(f"Too low.")  
def main():
    
    # Call function to display the heading
    display_heading() 
    
    # Main game loop
    while True:
        # Prompt user for the limit
        # Convert input to integer
         limit = int(input("Enter the limit: "))
         
        # Call play_game function with the limit
         play_game(limit)
        
        # Ask if user wants to play again (y/n)
         play_again = input("Do you want to play again (y/n): ")
        
        # Check if user wants to quit
         if play_again.lower() == 'n':
            break
        # If 'y', the loop continues automatically
    
    # Display goodbye message
    print(f"Bye!")
    
    # Add pause before program ends (matches sample output)
    input("Press any key to continue . . .")


if __name__ == "__main__":
    main()
