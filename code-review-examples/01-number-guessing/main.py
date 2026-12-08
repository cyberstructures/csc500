# =============================================================================
# STUDY COPY (annotated) -- Number Guessing Game
# =============================================================================
# ATTRIBUTION
#   Original author : Behdad Bahadivand Chegini
#   GitHub username : @behdad-bahadivand-chegini
#   Copyright line  : "Copyright (c) 2024 Behdad Bahadivand Chegini"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects
#   Source folder   : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/tree/main/number_guessing_game
#   Source file     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/number_guessing_game/main.py
#   Snapshot        : commit 98680c4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  The computer picks a secret whole number from 1 to 100. You guess until
#  you find it; after each guess it says 'too low' or 'too high'. Then it
#  asks whether you want another round.
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 main.py
#
# CONCEPTS COVERED
#  - import and the random module (random.randint)
#  - input() always returns text (str); int() converts it
#  - while True + break / continue
#  - if / elif / else and comparison operators
#  - try / except ValueError for bad input
#  - f-strings, a counter variable (+= 1)
#  - functions with docstrings; if __name__ == "__main__":
#
# PROGRAM FLOW
#  1. Python reads the file top to bottom and defines two functions.
#  2. The last two lines call main() (only when run directly).
#  3. main() loops: play one round, ask 'play again?', stop on anything but y/yes.
#  4. One round = pick secret, then loop: read guess -> validate -> compare.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================


# Purpose: load Python's built-in 'random' module (no install needed).
# Where used: random.randint() on line 71 picks the secret number.
# Real world: every Python file starts with imports; the standard library
# is the first place to look before installing anything with pip.
# Java: like 'import java.util.Random;' (but you call random.xxx(), and
# there is no 'new Random()' object to create).
import random

# Purpose: play ONE complete round and return when the player wins.
# Where used: called from main() on line 179, once per round.
# Real world: 'one function = one job' makes code testable and reusable.
# Note: the triple-quoted text right below 'def' is a docstring; Python
# stores it as the function's documentation (like a Javadoc comment, but
# readable at run time with help(play_number_guessing_game)).
def play_number_guessing_game():
    """
    Starts the Number Guessing Game where the player tries to guess a randomly selected number.
    """
    # random.randint(1, 100) includes BOTH ends (1 and 100 are possible).
    # Java contrast: new Random().nextInt(100) gives 0..99, so Java needs +1.
    # No type declaration here: Python works out that this is an int.
    number_to_guess = random.randint(1, 100)
    number_of_guesses = 0

    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.\n")

    # Purpose: keep asking until the player wins. 'break' (line 151) is the exit.
    # Where used: the loop body is lines 113-156; 'continue' and 'break' steer it.
    # Real world: 'loop until valid / until done' is the shape of every menu,
    # login prompt, and retry loop.
    #
    # ALTERNATIVES (input validation: how else could lines 113-156 check input?)
    #   1) Helper function that loops until the input is valid (reusable):
    #        def read_int(prompt, low, high):
    #            while True:
    #                try:
    #                    n = int(input(prompt))
    #                except ValueError:
    #                    print('Please type a whole number.')
    #                    continue
    #                if low <= n <= high:
    #                    return n
    #                print(f'Please enter a number from {low} to {high}.')
    #      Verdict: BEST once you need the same check twice (calculator, menus).
    #   2) Look before you leap with str.isdigit():
    #        text = input('Enter your guess: ')
    #        if not text.isdigit():
    #            print('Digits only.')
    #            continue
    #        guess = int(text)
    #      Verdict: short, but ' 7' (with a space) is rejected although int() takes it;
    #      and some non-ASCII digits pass isdigit() yet crash int(). Fragile.
    #   3) Validate with a regular expression: re.fullmatch(r'\d{1,3}', text)
    #      Verdict: overkill for this; useful for IDs, phone numbers, emails.
    #   4) Ask for forgiveness (the original): try int(...) except ValueError.
    #      Verdict: the Python idiom (EAFP). Python's own parser decides what
    #      counts as a number, so you never guess its rules wrong.
    # Why the original choice: it is robust and idiomatic; the only upgrade
    # worth making is moving it into a helper (option 1) when reused.
    while True:
        # try/except: Python runs the 'try' body; if int() raises ValueError, it
        # jumps straight to 'except ValueError' (line 155). Java: try/catch.
        try:
            # input() always returns a str, even if the user types digits.
            # Java: like Scanner.nextLine(). Here 'guess' holds text for now.
            guess = input("Enter your guess: ")
            # Re-using the name 'guess' for the converted number is legal (dynamic
            # typing), but changing a variable's type can confuse readers; naming the
            # text 'raw_guess' is a common clean-up. int('abc') raises ValueError.
            guess = int(guess)
            # QUIRK/BUG: this counter goes up BEFORE the range check below, so a
            # guess like 500 (rejected on line 133) still counts as an attempt, and
            # the final 'N tries' message can be too high.
            # Fix (comments only): move 'number_of_guesses += 1' to after the range
            # check, e.g. just before the 'if guess < number_to_guess:' line.
            # '+= 1' is shorthand for 'x = x + 1'. Python has no ++ operator.
            number_of_guesses += 1

            # 'or' is Python's logical OR (Java: ||). Also 'and' and 'not'.
            # Equivalent: 'if not 1 <= guess <= 100:' -- Python allows chained
            # comparisons, which read like math. Verdict: the chained form is the
            # more Pythonic of the two; the original is perfectly clear too.
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.\n")
                # 'continue' skips the rest of this loop pass and starts the next one
                # (back at line 110), so an out-of-range guess is simply asked again.
                continue

            # The comparison chain: exactly one branch below runs per guess.
            # if / elif / else is Java's if / else if / else.
            if guess < number_to_guess:
                print("Too low! Try again.\n")
            elif guess > number_to_guess:
                print("Too high! Try again.\n")
            else:
                # f-string: the f before the quote lets {expressions} sit inside the
                # text. Java: String.format("...%d...", n) or string concatenation.
                print(f"Congratulations! You guessed the number in {number_of_guesses} tries!\n")
                # 'break' leaves the nearest enclosing loop (the while on line 110),
                # which ends play_number_guessing_game() and returns to main().
                break
        # Runs only if int() failed above. 'ValueError' is the specific error for
        # 'right type, wrong content'. Catching the specific error (not a bare
        # 'except:') is good practice so real bugs are not hidden.
        except ValueError:
            print("Invalid input. Please enter an integer between 1 and 100.\n")

# Purpose: outer loop that replays the game until the player says no.
# Where used: called once, from the last two lines of the file.
# Real world: a 'main()' that wires smaller functions together is the
# standard entry-point layout for scripts and command-line tools.
def main():
    """
    Manages the game sessions and replay functionality.
    """
    # ALTERNATIVES (the replay question):
    #   1) Original: play_again not in ('yes', 'y')  -- anything else quits.
    #      Verdict: forgiving of typos in the safe direction (quit), simple.
    #   2) text.startswith('y') after .lower():
    #        if not play_again.startswith('y'): break
    #      Verdict: accepts 'y', 'yes', 'yeah', 'yep'; shortest, a bit loose.
    #   3) A set for membership: play_again not in {'y', 'yes'}
    #      Verdict: same result; sets shine when the list of options is long.
    #   4) A do-while style: 'while True: play(); if not ask(): break' (this
    #      file already is one -- Python has no do-while keyword).
    # Why the original choice: a tuple membership test is easy to read and
    # easy to extend ('yes', 'y', 'ok').
    while True:
        play_number_guessing_game()
        # .strip() removes surrounding spaces; .lower() makes it lowercase. Chaining
        # like input(...).strip().lower() runs left to right on the result of the
        # previous call (like a Java builder chain). 'in' tests membership.
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again not in ('yes', 'y'):
            print("Thank you for playing!")
            break
        # blank line between rounds (print() with no argument prints '\n')
        print()  # Add a blank line for better readability between games

# Purpose: run main() only when this file is executed directly
# (python3 main.py), not when another file does 'import main'.
# Where used: this is the program's entry point. Java: it plays the role
# of 'public static void main(String[] args)', except Python does not
# REQUIRE a main function; this is a convention.
if __name__ == "__main__":
    main()

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of number_guessing_game/main.py by Behdad Bahadivand
# Chegini (@behdad-bahadivand-chegini). Copyright line from LICENSE:
# "Copyright (c) 2024 Behdad Bahadivand Chegini". Licensed under the MIT
# License; full text in LICENSE in this folder. Only comments were added; the
# executable code is unchanged. Study material only, not part of any graded
# submission. Source:
# https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/number_guessing_game/main.py
# =============================================================================
