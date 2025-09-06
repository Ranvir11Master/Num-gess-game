import random

number = random.randint(1, 100)
print("Guess the number from (1 to 100). you have 5 attempts.")

for attermpt in range(5):
    guess = int(input("Enter your guess: "))
    if guess == number:
        print("🎉 Correct!")
        break
    elif guess < number:
        print("📉 Too low!")
    else:
        print("📈 Too high!")
else: 
    print(f"❌ Out of attempts! The number was {number}.")
