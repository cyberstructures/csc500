# =============================================================================
# STUDY COPY (annotated) -- Rock, Paper, Scissors
# =============================================================================
# ATTRIBUTION
#   Original author : Behdad Bahadivand Chegini
#   GitHub username : @behdad-bahadivand-chegini
#   Copyright line  : "Copyright (c) 2024 Behdad Bahadivand Chegini"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects
#   Source folder   : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/tree/main/rock_paper_scissors
#   Source file     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/rock_paper_scissors/main.py
#   Snapshot        : commit 98680c4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  You pick 1 (Rock), 2 (Paper) or 3 (Scissors); the computer picks at
#  random; the program announces a tie, a win or a loss, then asks whether
#  to play again.
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 main.py
#
# CONCEPTS COVERED
#  - functions that return values (return)
#  - lists and indexing (a list literal indexed with [n - 1])
#  - random.choice picks one item from a list
#  - compound conditions with and / or, line continuation with a backslash
#  - try / except ValueError, and 'raise' to trigger an error on purpose
#  - while True menu-style loop; f-strings
#
# PROGRAM FLOW
#  1. main() prints a welcome and enters a loop.
#  2. Each pass: show menu -> read a number 1-3 -> map it to a name.
#  3. The computer's pick comes from get_computer_choice().
#  4. determine_winner() returns the result text, which main() prints.
#  5. Ask 'play again?'; only 'yes' continues, anything else exits.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================

# Purpose: load the random module. Where used: random.choice on line 67.
import random

# Purpose: return the computer's move as text ('Rock', 'Paper', 'Scissors').
# Where used: called once per round from main() (line 155).
# Real world: isolating 'where does the random/AI/opponent choice come
# from' in one function lets you swap in a smarter opponent later without
# touching the rest of the game.
def get_computer_choice():
    """
    Randomly selects Rock, Paper, or Scissors for the computer.
    """
    # A list of three strings. Lists keep order and are indexed from 0.
    # Java: roughly 'List<String> choices = List.of(...)' (but no type shown).
    choices = ['Rock', 'Paper', 'Scissors']
    # random.choice(seq) returns one random element; no index maths needed.
    # Alternative: choices[random.randrange(len(choices))] -- same effect,
    # more typing and an off-by-one risk. random.choice is the idiom.
    return random.choice(choices)

# Purpose: decide the outcome for one round and return a message string.
# Where used: main() line 159 prints whatever this returns.
# Real world: separating 'game rules' (this) from 'input/output' (main)
# lets you unit-test the rules without typing anything.
#
# ALTERNATIVES (how else could the winning rules be written?)
#   1) Dictionary of 'what beats what' (data instead of code):
#        BEATS = {'Rock': 'Scissors', 'Scissors': 'Paper',
#                 'Paper': 'Rock'}
#        if player_choice == computer_choice: return "It's a tie!"
#        if BEATS[player_choice] == computer_choice: return 'You win!'
#        return 'You lose!'
#      Verdict: BEST for readability and for growing the game (Rock-Paper-
#      Scissors-Lizard-Spock just adds data). Preferred in real code.
#   2) Set of winning pairs:
#        WINS = {('Rock', 'Scissors'), ('Scissors', 'Paper'),
#                ('Paper', 'Rock')}
#        if (player_choice, computer_choice) in WINS: ...
#      Verdict: very readable; tuples in a set give fast, clear lookups.
#   3) Modular arithmetic on list positions (0=Rock, 1=Paper, 2=Scissors):
#        diff = (p_index - c_index) % 3   # 0 tie, 1 win, 2 lose
#      Verdict: compact and clever; hard to read and hard to extend. Avoid
#      unless the 'trick' is explained in a comment.
#   4) match/case (Python 3.10+):
#        match (player_choice, computer_choice):
#            case ('Rock', 'Scissors') | ('Paper', 'Rock'): ...
#      Verdict: modern and expressive; fine for a handful of cases, noisy
#      for many.
# Why the original choice: spelling out every winning case is the easiest
# to follow for a first project, but it is the most repetitive. Option 1
# is the better choice to adopt next.
def determine_winner(player_choice, computer_choice):
    """
    Determines the winner based on player and computer choices.
    """
    # Same moves -> tie. Comparing strings with == is case-sensitive; the
    # menu numbers (1-3) are mapped to exact names so this always matches.
    # Java: use .equals() for strings; Python's == compares text by value.
    if player_choice == computer_choice:
        return "It's a tie!"
    elif (player_choice == 'Rock' and computer_choice == 'Scissors') or \
         (player_choice == 'Scissors' and computer_choice == 'Paper') or \
         (player_choice == 'Paper' and computer_choice == 'Rock'):
        return "You win!"
    else:
        return "You lose!"

# Purpose: the game loop: menu, read choice, compute result, replay.
# Where used: called by the last two lines of the file.
def main():
    """
    Main function to run the Rock, Paper, Scissors game.
    """
    print("Welcome to Rock, Paper, Scissors!\n")

    # 'while True' repeats forever until a 'break' (line 172) ends it.
    while True:
        print("Choose your option:")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")

        # QUIRK/BUG: the next ~12 lines use an exception for ordinary flow. If the
        # number is out of range, the code RAISES ValueError on line 145 only so
        # the 'except' on line 162 can print the message. It works, but a plain
        # 'if ... print(...); continue' is simpler and easier to follow.
        # Also note: after an invalid choice, 'continue' (line 164) skips the
        # 'play again?' question and shows the menu again -- that is intended.
        try:
            # int(input(...)): input() gives text, int() converts it. If the user types
            # 'abc', int() raises ValueError and Python jumps to line 162.
            player_input = int(input("Enter your choice (1-3): "))
            # Range check. Chained form: 'if not 1 <= player_input <= 3:'.
            if player_input < 1 or player_input > 3:
                # 'raise ValueError' creates the error yourself and sends control to the
                # matching 'except' block. Java: 'throw new IllegalArgumentException()'.
                raise ValueError

            # A list literal that is indexed immediately: ['Rock','Paper','Scissors']
            # [player_input - 1]. Menu numbers start at 1 but list positions start at
            # 0, hence the '- 1'.
            # QUIRK: this repeats the same three names as line 63. If one list is
            # edited and the other is not, the game breaks. A module-level constant
            # CHOICES = ['Rock', 'Paper', 'Scissors'] used in both places would be
            # safer ('Don't Repeat Yourself').
            player_choice = ['Rock', 'Paper', 'Scissors'][player_input - 1]
            computer_choice = get_computer_choice()

            # f-string with two {placeholders}. '\n' at the start prints a blank line.
            print(f"\nYou chose {player_choice}. The computer chose {computer_choice}.")
            print(determine_winner(player_choice, computer_choice))
        # Runs when int() fails OR when line 145 raises. Both cases print the same
        # message, which is the whole reason the 'raise' trick works.
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 3.\n")
            continue

        # QUIRK: only the exact word 'yes' continues here. Typing 'y' quits the
        # game, unlike the number-guessing program in this series that accepts
        # 'y' or 'yes'. Fix: 'if play_again not in ("yes", "y"):'.
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
            print("Thanks for playing! Goodbye!")
            break

# Entry point guard: run main() only when this file is executed directly.
# Java: the role of 'public static void main'.
if __name__ == "__main__":
    main()

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of rock_paper_scissors/main.py by Behdad Bahadivand
# Chegini (@behdad-bahadivand-chegini). Copyright line from LICENSE:
# "Copyright (c) 2024 Behdad Bahadivand Chegini". Licensed under the MIT
# License; full text in LICENSE in this folder. Only comments were added; the
# executable code is unchanged. Study material only, not part of any graded
# submission. Source:
# https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/rock_paper_scissors/main.py
# =============================================================================
