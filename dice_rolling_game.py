# loop
# ASK: roll the dice?
# if user enters y
# .   generate 2 numbers
# if user enters n
# .    print thank you message
# terminate
# else
# print invalid choice


import random

while True:
    choice = input("Roll The Dice (y/n) : ").lower()
    if choice == 'y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f'({die1}, {die2})')
    elif choice == 'n':
        print("Thanks For Playing")
        break
    else:
        print("Inavalid Choice")
