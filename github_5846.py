import random

Lucky_number=random.randint(1,100)
attempts=0
max_attempts=7

print("welcome to Lucky Number Game")
print("The computer has selected a number between 1-100")
print("You can Try to guess it. (Within 7 attempts)")
print("----------------------------------------------------------------------------------------------------")


while attempts < max_attempts:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == Lucky_number:
        print(f"Congratulations! You found the lucky number in {attempts} attempts.")
        break
    elif guess > Lucky_number:
        print("Too High!")
    else:
        print("Too Low!")

    if attempts < max_attempts:
        print(f"Attempts left: {max_attempts - attempts}\n")

else:
    print(f" Sorry! You've used all {max_attempts} attempts.")
    print(f"The lucky number was: {Lucky_number}")
