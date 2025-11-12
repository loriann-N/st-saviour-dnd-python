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
    # role = input('Role: ')
    score = 0

    # print('Your name is ' + name + ' and your role is ' + role + '.')
    print_dramatic_text('Welcome to my trivia game ' + name + '!')
    print_dramatic_text('Here is your first question ...')
    answer = input('Question 1: What is the largest animal on earth? ')
    if answer == 'whale':
        print('Correct!')
        score += 1
    else:
        print('Sorry ... that is incorrect!')

    answer = input('Question 2: What is the fastest animal on earth? ')
    if answer == 'falcon':
        print('Correct..time to level up')
        score += 1
    else: 
        print('Sorry..try again')
    
    answer = input('Question 3: What is the smallest country in the world by land area?')
    if answer == 'Vatican City':
        print('Correct!')
        score += 1
    else:
        print ('Sorry..maybe next time')
    
    answer = input ('Question 4: What year did the titanic sink?')
    if answer == '1912':
        print ('Correct..Wow your really good!')
        score += 1
    else:
        print ('Better luck next time..')
    
    answer = input ('Question 5 : Which American president appears on a one-dollar bill?')
    if answer == 'George Washington':
            print ('Correct!.. You know your money!$')
            score += 1
    else: 
            print ('Incorrect..')

    answer = input ('Question 6: Guess what number im thinking 1 through 5?')
    if answer == '2':
            print ('Correct.. Are you reading my mind?!')
            score += 1
    else: 
            print ('Incorrect')
        
    answer = input ('Question 7 : How many stripes are on the U.S flag?')
    if answer == '13':
            print ('Correct!')
            score += 1 
    else: 
            print('Incorrect')
        
    answer = input ('Question 8: Which U.S. state has the most volcanoes?')
    if answer == 'alaska': 
            print ('Correct')
            score += 1
    else: 
            print ('Sorry maybe next time..')

    answer = input ('Question 9: Who directed Jurassic Park')
    if answer == 'Steven Spielberg':
            print ('Wow! Triple Points for that one!')
            score +=3
    else:
            print ('Better luck next time :(')
            
    answer = input ('Question 10 : Why was 6 scared of 7?')
    if answer == 'Because 7 ate 9':
          print ('6..7,6..7')
          score +=6
    else:
          print ('Sorry..Incorrect')
    answer = input ('Question 11 : Guess what number I am thinking 30-40')
    if answer == '34':
          print ('Correct')
    else:
          print ('Sorry Incorrect..')
          score +=1
    

    
    

    # input('Press Enter to roll a d20.')
    # roll = random.randint(1, 20)
    # draw_d20(roll)

    print_dramatic_text('Congratulations ' + name + ' your score is ' + str(score) + '!')
