import random
import pandas as pd

print('Some changes')
print("This is now connected to a remote repo.")

print('Something else')
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 50]
}
data_frame = pd.DataFrame(data)
print(data_frame)







# external modules
# simple guessing game
# computer picks a random number and then we have to guess that number
# win or lose
# requirements
# print("This is a guessing game")
# computer_pick = random.randint(0, 50)
# print("Guess a number between 0 and 50 inclusive")
# # looping
# playing = True
# number_of_guesses = 0
# lower_limit = 0
# upper_limit = 50

# while number_of_guesses < 6:
#     guess = input()
#     number_of_guesses = number_of_guesses + 1
#     print(f'Your guess is: {guess}.')

#     if int(guess) == computer_pick:
#         print('You won the game.')
#         print(f'The computer guess is {computer_pick}')
#         # playing = False
#     elif int(guess) != computer_pick and number_of_guesses == 5:
#         print('Sorry you have lost the game')
#     elif int(guess) > computer_pick and int(guess) <= upper_limit:
#         print("Your guess is greater than what the computer picked.")
#         print('Try another number which is lower: ')
#     elif int(guess) < computer_pick and int(guess) >= lower_limit:
#         print("Your guess is lower than what the computer picked.")
#         print('Try another number which is higher: ')
#     elif int(guess) < lower_limit or int(guess) > upper_limit:
#         print(f'Your guess is out of range, enter a number between {lower_limit} and {upper_limit}')
    

# print(f'Your guesses were {number_of_guesses}')