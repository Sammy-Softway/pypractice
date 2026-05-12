import random

number = random.randint(1, 100)

while True:
    user_input = input('Guess a Number between 1 - 100: ')
    try:
        guess = int(user_input)
    except ValueError:
        print('Please enter a valid number!')
        continue
    if guess > number:
        print('Your guess is greater than the number')
    elif guess < number:
        print('Your guess is lesser than the number')
    else:
        print(f'{guess} is the right guess')
        break
