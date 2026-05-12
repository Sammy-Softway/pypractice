import random

emojis = {'r': '🪨', 'p': '📃', 's': '✂️'}
options = tuple(emojis.keys())

while True:
    user = input('Rock, Papper, or Scissors (r / p / s): ').lower()
    if user not in options:
        print('Invalid choice!')
        continue

    bot = random.choice(options)

    print(f'You chose {emojis[user]}')
    print(f'Computer chose {emojis[bot]}')

    if user == bot:
        print('Tie game!')

    elif(
        (user == 'r' and bot == 's') or
        (user == 'p' and bot == 'r') or
        (user == 's' and bot == 'p')
    ):
        print('You win!')

    else:
        print('You lost!')

    play_on = input('Continue? (y/n): ').lower()
    if play_on == 'n':
        break
