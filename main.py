"""
Homework – Lucky Numbers
Write the following Python functions

Function 1
Create a function:

def get_lucky_numbers(amount: int) -> tuple[int]:
    pass
Mission:

Generate a tuple of random numbers
The tuple should contain amount numbers
Each number must be between 1 and 100
Example

get_lucky_numbers(3)
Possible output

(17, 83, 4)
Function 2
Create a function:

def input_until_lucky(lucky_numbers: tuple) -> int:
    pass
Mission:

The function receives the tuple of lucky numbers
Ask the user to input numbers
Continue asking until the user guesses one of the lucky numbers
When the user guesses correctly, stop the loop
Return the number of attempts the user needed
Example

Lucky numbers

(17, 83, 4)
User inputs

10
25
83
Output

3
"""

# function 1:
import random
def get_lucky_numbers(amount: int) -> tuple[int]:
    """
    returnstuple of random ints between 1 - 100
    :param amount: how many numbers
    :return: tuples of random ints
    """
    pass

    if amount <= 0:
        return tuple()

    result = []
    for _ in range(amount):
        result.append(random.randint(1, 100))

    return tuple(result)

# function 2:
def input_until_lucky(lucky_numbers: tuple) -> int:
    """
    input numbers from user until guessed the lucky numbers
    :param lucky_numbers: number to guess
    :return: how many attempts the user needed
    """
    pass

    count = 0
    while True:
        try:
            user_guess = int(input('Guess a number 1-100? '))
        except:
            print(f'invalid')
            continue

        if user_guess in lucky_numbers:
            print(f'You guessed the lucky number {user_guess}')
            return count

lucky_numbers = get_lucky_numbers(30)
print(lucky_numbers)
attempts = input_until_lucky(lucky_numbers)
print(f"it took you {attempts} attempts")



