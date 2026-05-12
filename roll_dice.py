import random

while True:
    toss = input('Roll dice? (y/n): ').lower()

    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)

    if toss == 'y':
        print(f'{die1}, {die2}')
    elif toss == 'n':
        print('Thanks for playing!')
        break
    else:
        print('Invalid choice!')
