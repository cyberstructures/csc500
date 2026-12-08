# =============================================================================
# STUDY COPY (annotated) -- Password Generator
# =============================================================================
# ATTRIBUTION
#   Original author : Behdad Bahadivand Chegini
#   GitHub username : @behdad-bahadivand-chegini
#   Copyright line  : "Copyright (c) 2024 Behdad Bahadivand Chegini"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects
#   Source folder   : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/tree/main/password_generator
#   Source file     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/password_generator/main.py
#   Snapshot        : commit 98680c4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  Asks for a length (8-20) and which kinds of characters to allow (upper,
#  lower, digits, punctuation), then prints a random password built from
#  those characters. Offers to generate another.
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 main.py
#
# CONCEPTS COVERED
#  - the string module's ready-made character sets
#  - building a string with += and ''.join(...)
#  - a generator expression and the throwaway name _
#  - turning a comparison into a True/False flag (== 'yes')
#  - 'raise' inside 'try' and 'except ... as e'
#  - truthiness: an empty string counts as False (if not characters:)
#
# PROGRAM FLOW
#  1. main() asks for a valid length (loops until 8-20).
#  2. Four yes/no questions become four True/False flags.
#  3. generate_password() builds a pool of allowed characters, then picks
#  4. 'length' random characters from it.
#  5. main() prints the result (or the error text), then asks to repeat.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================


# Purpose: 'random' picks random items; 'string' provides constants such
# as string.ascii_uppercase. Where used: generate_password(), lines
# 79-118. Real world: both are in the standard library; for passwords
# that must be hard to guess use the 'secrets' module instead (see the
# comparison of random-choice options at line 118).
import random
import string

# Purpose: build the password from the requested character types.
# Where used: called once per loop in main(), line 172.
# Real world: every sign-up form, password manager and test-data tool
# has a function shaped like this one (options in, one string out).
# Java: a method with five parameters; here the four booleans are plain
# True/False values, with no 'boolean' keyword needed.
def generate_password(length, use_upper, use_lower, use_numbers, use_special):
    """
    Generates a random password based on the specified criteria.
    """
    # Start with an empty string and grow it with += (strings are immutable,
    # so each += makes a NEW string; fine for 4 additions, slow in a big loop).
    characters = ""
    
    # Purpose: add each wanted character set to the pool.
    # string.ascii_uppercase is 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; ascii_lowercase,
    # digits ('0123456789') and punctuation (!"#$%&... ) work the same way.
    # Tip (table-driven version): keep (flag, characters) pairs in a list and
    # join the ones whose flag is True; adding a character type then costs one
    # line. The four 'if' blocks here are clearer for a first read.
    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_numbers:
        characters += string.digits
    if use_special:
        characters += string.punctuation

    # Truthiness: an empty string is treated as False, so 'not characters'
    # means 'no character type was chosen'. Java: you would write
    # characters.isEmpty().
    # QUIRK/BUG (design): the error is returned as a normal string, so
    # this function returns a PASSWORD on success and a MESSAGE on failure.
    # The caller then has to sniff the text (see the check on line 179).
    # Fix (comments only): 'raise ValueError(...)' here and catch it in
    # main(), or return None.
    if not characters:
        return "Error: At least one character type must be selected."

    # ALTERNATIVES (picking 'length' random characters)
    #   1) Original: ''.join(random.choice(characters) for _ in range(length))
    #      A generator expression makes one random character per loop pass;
    #      '_' is a conventional name for 'I do not need this value';
    #      ''.join glues the pieces together (Java: String.join).
    #      Verdict: readable and correct for games and test data.
    #   2) random.choices(characters, k=length) then ''.join(...):
    #        password = ''.join(random.choices(characters, k=length))
    #      Verdict: shorter, same behaviour (repeats allowed); idiomatic.
    #   3) secrets.choice (cryptographically secure randomness):
    #        import secrets
    #        password = ''.join(secrets.choice(characters) for _ in range(length))
    #      Verdict: BEST for real passwords. 'random' is predictable if an
    #      attacker learns its internal state; 'secrets' is built for this.
    #   4) random.sample(characters, length):
    #      Verdict: no repeated characters and fails if length > len(pool);
    #      weaker passwords. Avoid for this job.
    # Better choice: option 3 for any real password; option 1 is fine for
    # learning. Neither guarantees one of EACH chosen type appears; real
    # generators add that step.
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Purpose: ask for options, call generate_password(), print, repeat.
# Where used: the last two lines of the file call it.
def main():
    """
    Main function to run the Password Generator.
    """
    print("Welcome to the Password Generator!\n")

    # Outer loop: one pass = one generated password. 'continue' on line 147
    # re-asks for the length without leaving the loop.
    while True:
        try:
            # QUIRK: the next lines deliberately 'raise ValueError' INSIDE the try
            # so the same 'except ValueError' catches it. That works, but notice
            # what the user sees from 'print(e)':
            #   - typing 'abc' prints Python's own text: "invalid literal for int()
            #     with base 10: 'abc'" (not friendly), and
            #   - typing 30 prints the custom 'Length must be between 8 and 20.'.
            # Fix: two separate messages (one in an 'except', one in an 'if').
            length = int(input("Enter the desired password length (8-20): "))
            if length < 8 or length > 20:
                raise ValueError("Length must be between 8 and 20.")
        # 'except ValueError as e' binds the error object to the name e;
        # printing it shows its message. Java: catch (NumberFormatException e).
        except ValueError as e:
            print(e)
            continue

        # Comparison-as-value: the right side ends in == 'yes', so the variable
        # ends up True or False (not the text). Only the exact word yes counts.
        # QUIRK: these four lines repeat the same pattern.
        #
        # ALTERNATIVES (yes/no questions)
        #   1) Original: repeat the prompt and compare each time.
        #      Verdict: simple; four copies means four places to fix.
        #   2) A tiny helper used four times:
        #        def ask_yes_no(prompt):
        #            answer = input(prompt + ' (yes/no): ')
        #            return answer.strip().lower() in ('y', 'yes')
        #        use_upper = ask_yes_no('Include uppercase letters?')
        #      Verdict: BEST. One place to change; accepts 'y' and 'yes'.
        #   3) Loop over (label, key) pairs and fill a dict of answers.
        #      Verdict: scales to many options, but harder to read at first.
        #   4) Command-line flags with argparse instead of questions.
        #      Verdict: ideal for scripts used by other programs; less friendly
        #      for a first interactive demo.
        use_upper = input("Include uppercase letters? (yes/no): ").strip().lower() == 'yes'
        use_lower = input("Include lowercase letters? (yes/no): ").strip().lower() == 'yes'
        use_numbers = input("Include numbers? (yes/no): ").strip().lower() == 'yes'
        use_special = input("Include special characters? (yes/no): ").strip().lower() == 'yes'

        password = generate_password(length, use_upper, use_lower, use_numbers, use_special)
        
        # QUIRK/BUG: telling an error from a password by looking for the word
        # 'Error' inside it is fragile. A valid random password can contain
        # the letters E-r-r-o-r (rare, but possible) and would then be thrown
        # away as an 'error'. Safer: return None/raise (see line 95) and check
        # 'if password is None:'.
        if "Error" in password:
            print(password)
        else:
            print(f"\nGenerated Password: {password}\n")

        # Replay question; anything except 'yes' exits via 'break'.
        play_again = input("Do you want to generate another password? (yes/no): ").strip().lower()
        if play_again != 'yes':
            print("Thanks for using the Password Generator! Goodbye!")
            break

# Entry-point guard: main() runs only when this file is executed directly.
if __name__ == "__main__":
    main()

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of password_generator/main.py by Behdad Bahadivand
# Chegini (@behdad-bahadivand-chegini). Copyright line from LICENSE:
# "Copyright (c) 2024 Behdad Bahadivand Chegini". Licensed under the MIT
# License; full text in LICENSE in this folder. Only comments were added; the
# executable code is unchanged. Study material only, not part of any graded
# submission. Source:
# https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/password_generator/main.py
# =============================================================================
