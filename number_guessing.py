import random
print("Welcome to random number guessing game")
print("I have selected a number between 1 to 100")
print("try to guess it")
number=random.randint(1,100)
tries = 0
while True:
    guess = int(input("Enter your guess:"))
    tries += 1
    if guess < number:
        print("Too low , try again:")
    elif guess > number:
        print("Too high , try again:")
    else:
        print(f"Correct!You guessed it right:")
        break;