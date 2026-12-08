# =============================================================================
# STUDY COPY (annotated) -- Hangman
# =============================================================================
# ATTRIBUTION
#   Original author : Behdad Bahadivand Chegini
#   GitHub username : @behdad-bahadivand-chegini
#   Copyright line  : "Copyright (c) 2024 Behdad Bahadivand Chegini"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects
#   Source folder   : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/tree/main/hangman_game
#   Source file     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/hangman_game/main.py
#   Snapshot        : commit 98680c4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  The computer picks a secret word from a short list. You guess one letter
#  at a time. Each wrong guess costs one of six attempts. You win when every
#  letter has been found. (There is no stick-figure drawing; just a counter.)
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 main.py
#
# CONCEPTS COVERED
#  - random.choice from a list of words
#  - string building in a loop vs ''.join
#  - list vs set: ordered record of guesses vs unique letters still needed
#  - set.issubset and the 'in' operator
#  - string methods: strip, lower, isalpha; len()
#  - while with a compound condition; continue; f-strings
#  - sorted() and ', '.join(...) for tidy output
#
# PROGRAM FLOW
#  1. main(): choose a word, call play_hangman(word).
#  2. play_hangman(): set 6 attempts, no guesses yet; loop while attempts remain
#  3. and some letters are still missing.
#  4. Each pass: show progress -> read one letter -> validate -> score it.
#  5. After the loop: print win or loss message.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================

# Purpose: load the random module. Where used: get_random_word(), line
# 64.
import random

# Purpose: choose the secret word. Where used: main(), line 202.
# Note: this is a one-line wrapper around random.choice. Wrappers like this
# earn their keep when the logic might change later (say, choosing by
# difficulty or avoiding repeats); today it could be inlined.
# Real world: isolating 'where does the answer come from?' makes it easy
# to swap a word list for a file, a database, or a web API.
def get_random_word(word_list):
    """
    Selects a random word from the provided word list.
    """
    return random.choice(word_list)

# Purpose: turn the secret word into display text such as 'p _ t _ _ n'.
# Where used: play_hangman(), line 145, once per guess.
# Real world: 'render the current state as text' is how every terminal UI,
# logger and report generator works.
#
# ALTERNATIVES (building the display string)
#   1) Original: start with '' and += each piece; strip() the extra space.
#      Verdict: easy to trace; every += creates a new string (strings are
#      immutable), which only matters for very long loops.
#   2) join with a generator expression and a conditional expression:
#        return ' '.join(ch if ch in guessed_letters else '_' for ch in word)
#      Verdict: BEST. No trailing space to strip, no temp variable, one
#      line. 'A if cond else B' is Python's ternary (Java: cond ? A : B).
#   3) Build a list, then join it:
#        parts = []
#        for ch in word: parts.append(ch if ch in guessed_letters else '_')
#        return ' '.join(parts)
#      Verdict: the middle step between 1 and 2; good for teaching.
#   4) str.translate or a regular-expression substitution.
#      Verdict: too clever here; useful for large-scale text cleaning.
# Better choice: option 2 once you are comfortable with comprehensions;
# the original is perfectly correct.
def display_current_progress(word, guessed_letters):
    """
    Displays the word with guessed letters revealed and underscores for remaining letters.
    """
    # Starts empty; letters are added below. The final return calls .strip()
    # to remove the space that the last += leaves behind.
    display = ''
    for letter in word:
        if letter in guessed_letters:
            display += letter + ' '
        else:
            display += '_ '
    return display.strip()

# Purpose: run one full game for a given word.
# Where used: main(), line 203.
def play_hangman(word):
    """
    Main game loop for Hangman.
    """
    # Game state lives in three local variables:
    #   attempts_remaining: an int counted down on each wrong guess.
    #   guessed_letters:    a list (ordered, allows duplicates) of every
    #                       letter tried so far.
    #   word_letters:       a SET of the word's distinct letters (so 'loop'
    #                       becomes {'l', 'o', 'p'}). Sets ignore repeats.
    #                       Java: like a HashSet<Character>.
    attempts_remaining = 6
    guessed_letters = []
    # set(word) loops over the string's characters and keeps the unique ones.
    # 'in' on a set is a very fast lookup; on a list it scans one by one.
    # QUIRK (minor): guessed_letters is a list but only ever used for 'in',
    # sorted() and issubset(), so a set would also work and be faster;
    # the list is only 'needed' if you wanted to show guesses in order.
    word_letters = set(word)
    
    print("Welcome to Hangman!\n")

    # Loop condition: keep going while attempts remain AND not every letter
    # has been found. 'and' / 'not' are Python's &&, ! (spelled as words).
    #
    # ALTERNATIVES (the 'have we won?' test)
    #   1) Original: not word_letters.issubset(guessed_letters)
    #      'A.issubset(B)' is True when every item of A is in B.
    #      Verdict: reads like the rule of the game.
    #   2) Operator form: not word_letters <= set(guessed_letters)
    #      Verdict: same idea; compact but needs set-operator knowledge.
    #   3) all(): not all(ch in guessed_letters for ch in word)
    #      Verdict: very clear, and needs no separate set variable.
    #   4) Test the rendered text: '_' not in display_current_progress(...)
    #      Verdict: works, but ties game logic to display formatting; avoid.
    # Why the original choice: it states the rule directly. QUIRK (minor): the
    # same test is repeated after the loop (line 188); computing a 'won'
    # variable once would avoid the duplication.
    while attempts_remaining > 0 and not word_letters.issubset(guessed_letters):
        # f-string that calls a function inside {...}: the function's return
        # value is inserted into the text.
        print(f"Word to guess: {display_current_progress(word, guessed_letters)}")
        print(f"Attempts remaining: {attempts_remaining}")
        # sorted(...) returns a new alphabetical list; ', '.join(...) glues the
        # items into 'a, e, o'. Quote styles are mixed on purpose: single quotes
        # inside the double-quoted f-string (required before Python 3.12).
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}\n")

        # Chained string methods: strip spaces, then lowercase. Without lower(), a
        # capital 'A' would not match the lowercase word.
        guess = input("Enter a letter: ").strip().lower()

        # Input validation, two checks joined by 'or':
        #   len(guess) != 1   -> must be exactly one character
        #   not guess.isalpha() -> must be a letter (not a digit or symbol)
        # Either failure prints a message and 'continue' skips straight to the
        # next loop pass WITHOUT costing an attempt. (isalpha() also accepts
        # letters like 'e' with an accent; fine here because the words are ASCII.)
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetical character.\n")
            continue

        # Repeat guess: tell the player, do not penalise them, ask again.
        if guess in guessed_letters:
            print(f"You've already guessed '{guess}'. Try a different letter.\n")
            continue

        # append() adds to the END of a list (Java: list.add(x)).
        guessed_letters.append(guess)

        # Correct guess: nothing to update, because the display is recomputed
        # from guessed_letters every pass.
        if guess in word_letters:
            # QUIRK (style): this is an f-string with no {placeholders}, so the 'f' does
            # nothing. Linters flag it (Ruff F541). Plain "Good guess!\n" behaves the
            #   same.
            print(f"Good guess!\n")
        else:
            # Wrong guess: -= 1 subtracts from the counter. Loop ends at 0.
            attempts_remaining -= 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    # After the loop ended, find out WHY: win or out of attempts. Same test as
    # the loop condition above (see the QUIRK note on line 142).
    if word_letters.issubset(guessed_letters):
        print(f"Congratulations! You've guessed the word '{word}'!")
    else:
        print(f"Game Over! The word was '{word}'.")

# Purpose: set up the word list and start one game.
# Where used: the last two lines of the file call it.
# Real world: reading words from a file ('words.txt', one per line) would
# let the word list grow without editing code.
def main():
    """
    Initializes the word list and starts the Hangman game.
    """
    word_list = ['python', 'hangman', 'challenge', 'programming', 'dataclass', 'function', 'variable', 'loop']
    word = get_random_word(word_list)
    play_hangman(word)

# Entry-point guard: main() runs only when this file is executed directly.
if __name__ == "__main__":
    main()

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of hangman_game/main.py by Behdad Bahadivand Chegini
# (@behdad-bahadivand-chegini). Copyright line from LICENSE: "Copyright (c)
# 2024 Behdad Bahadivand Chegini". Licensed under the MIT License; full text
# in LICENSE in this folder. Only comments were added; the executable code is
# unchanged. Study material only, not part of any graded submission. Source:
# https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/hangman_game/main.py
# =============================================================================
