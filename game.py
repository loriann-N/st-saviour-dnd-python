import random
import time

from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?

    name = input('Name: ')

    print_dramatic_text('Welcome ' + name + ' to the guessing game!')

    r = random.randint(1, 100)
    answer = input('I\'m thinking of a number between 1 and 100 ... can you guess it? ')
    guesses = 1

    while int(answer) != r:
        if int(answer) > r:
            print_dramatic_text('Sorry, ' + str(answer) + ' is bigger than the number I\'m thinking of.')
        else:
            print_dramatic_text('Sorry, ' + str(answer) + ' is smaller than the number I\'m thinking of.')

        guesses += 1
        answer = input('Try again: ')

    print_dramatic_text('Congratulations ' + str(r) + ' was the number!')
    print_dramatic_text('You got it in ' + str(guesses) + ' guesses!')
