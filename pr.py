import random

is_running = True

while is_running:
    choice = random.randint(1, 100)
    
    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            
            if guess == 0:
                print("0 is not included")
                continue
            elif guess > 100:
                print("You can't enter a guess > 100")
                continue
            elif guess < 1:
                print("You can't enter a guess < 1")
                continue
                
            if choice == guess:
                print(f"{guess} is correct!")
                break
            elif choice > guess:
                print("Higher")
            elif choice < guess:
                print("Lower")
                
        except ValueError:
            print("Please enter a valid number")
            continue
    
    while True:
        again = input("Do you want to play again? (Y/N): ")
        if again.lower() == "y":
            break 
        elif again.lower() == "n":
            is_running = False
            break
        else:
            print("Enter a valid answer (Y/N)")

print("Thanks for playing!")
    

