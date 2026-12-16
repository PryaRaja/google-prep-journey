secret = int(input("Provide a secret number to guess: "))
guess = 0
count = 0
while guess != secret:
    guess = int(input("Guess the secret number: "))
    count = count + 1
    if guess == secret:
        print("You got it!!")
    elif guess < secret:
        print("Oops!! You guessed too low")
    elif guess > secret:
        print("Oops!! You guessed too high")
print("Number of tries took to guess the right secret number: ",count)
print("Completed...")
