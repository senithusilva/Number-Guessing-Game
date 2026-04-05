import random

wins = 0
losses = 0

while True:
    attempts = 0
    x = random.randint(1, 100)

    diff = input("Choose Easy/Medium/Hard: ").capitalize()

    if diff == "Easy":
        max_attempts = 10
    elif diff == "Medium":
        max_attempts = 7
    else:
        max_attempts = 5

    # We start a loop for the guessing part
    while attempts < max_attempts:
        try:
            y = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        attempts += 1

        if y < x:
            print("Too low!")
        elif y > x:
            print("Too high!")
        else:
            print("There you go CHAMP!")
            wins += 1
            if attempts <= 3:
                print("You are a beast!")
            break  # Exits the guessing loop because they won
    else:
        # This 'else' belongs to the 'while' loop.
        # It runs only if the loop finishes without hitting 'break'.
        print(f"Game Over! The number was {x}.")
        losses += 1

    play_again = input("Would you like to play again? (Y/N): ").upper()
    if play_again != "Y":
        break  # Exits the main game loop

print(f"\nFinal Score - Wins: {wins}, Losses: {losses}")
print("Thanks for playing!")