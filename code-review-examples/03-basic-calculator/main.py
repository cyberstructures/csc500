# =============================================================================
# STUDY COPY (annotated) -- Basic Calculator
# =============================================================================
# ATTRIBUTION
#   Original author : Behdad Bahadivand Chegini
#   GitHub username : @behdad-bahadivand-chegini
#   Copyright line  : "Copyright (c) 2024 Behdad Bahadivand Chegini"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects
#   Source folder   : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/tree/main/Basic_calculator
#   Source file     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/Basic_calculator/main.py
#   Snapshot        : commit 98680c4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  Repeatedly asks for a number, an operator (+ - * /) and a second number,
#  then prints the result. Dividing by zero prints an error message instead
#  of crashing. Typing something that is not a number as the FIRST value
#  ends the program.
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 main.py
#
# CONCEPTS COVERED
#  - defining functions with parameters; return values
#  - one-job-per-function design and a 'dispatcher' function
#  - float() conversion of text input
#  - try / except ValueError and try / except ZeroDivisionError
#  - if / elif / else chains comparing strings
#  - while True with break and continue; f-strings
#
# PROGRAM FLOW
#  1. main() prints a welcome and loops.
#  2. Read first number (non-number => say goodbye and stop).
#  3. Read operator text, then second number (non-number => ask again).
#  4. calculate() picks add/subtract/multiply/divide; result is printed.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================



# Purpose: add two numbers. Where used: calculate() calls it when the
# operator is '+' (line 139). The next three functions follow the same
# pattern: parameters in, one value out via 'return'.
# Real world: tiny single-purpose functions are what unit tests target.
# Java: like 'static double add(double a, double b)', except Python shows
# no types, so add(2, 3) and add('a', 'b') both work (ints; text joins).
def add(a, b):
    """
    Returns the sum of a and b.
    """
    return a + b

# Purpose: subtract b from a. Where used: calculate(), line 141.
def subtract(a, b):
    """
    Returns the difference of a and b.
    """
    return a - b

# Purpose: multiply. Where used: calculate(), line 143.
def multiply(a, b):
    """
    Returns the product of a and b.
    """
    return a * b

# Purpose: divide a by b, turning a ZeroDivisionError into a friendly
# message. Where used: calculate(), line 145.
# Real world: any function that can fail for predictable reasons (bad
# file, empty divisor, missing key) wraps the risky line in try/except.
# Python: '/' always gives a float (7 / 2 = 3.5, 4 / 2 = 2.0). Use '//'
# for whole-number division. Java: int / int silently truncates;
# double / 0 gives Infinity; Python raises ZeroDivisionError for both.
def divide(a, b):
    """
    Returns the quotient of a divided by b.
    Handles division by zero.
    """
    # QUIRK/BUG (design): this function returns a NUMBER on success but a
    # STRING on failure. The caller cannot tell them apart without checking,
    # and main() just pastes either one into 'Result: ... = {result}'.
    # Fix (comments only): let the error escape and handle it once, where
    # the user is told:  'return a / b' here, then in main():
    #     try: result = calculate(a, operator, b)
    #     except ZeroDivisionError: print('Cannot divide by zero.')
    # Returning None for 'no result' is another common choice.
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

# Purpose: a 'dispatcher' -- turns the operator symbol into the right
# function call. Where used: main(), line 208.
# Real world: dispatching on a command word is the heart of calculators,
# command-line tools, menus, and web routers.
#
# ALTERNATIVES (how else could the operator be chosen?)
#   1) Dictionary that maps symbol -> function (data, not branches):
#        OPERATIONS = {'+': add, '-': subtract, '*': multiply, '/': divide}
#        func = OPERATIONS.get(operator)
#        if func is None:
#            return "Invalid operator. Please use '+', '-', '*', or '/'."
#        return func(a, b)
#      Verdict: BEST here. Adding '**' or '%' is a one-line change, and
#      functions are ordinary values you can store in a dict.
#   2) The standard 'operator' module (no need to write add/subtract):
#        import operator as op
#        OPS = {'+': op.add, '-': op.sub, '*': op.mul, '/': op.truediv}
#      Verdict: shortest and idiomatic, but it hides the lesson of writing
#      your own functions; use it in real code.
#   3) match/case (Python 3.10+):
#        match operator:
#            case '+': return add(a, b)
#            case '/': return divide(a, b)
#            case _:   return 'Invalid operator.'
#      Verdict: clean for fixed small sets of cases; like Java's switch.
#   4) eval(f'{a} {operator} {b}')
#      Verdict: NEVER. eval runs any text as code, so user input could
#      delete files. Shown only so you recognise the trap.
# Why the original choice: an if/elif chain is the most direct for a
# first lesson. The dictionary (option 1) is the better choice to learn
# next because it removes the repetition.
def calculate(a, operator, b):
    """
    Calls the appropriate arithmetic function based on the operator.
    """
    # '==' compares text by value. Java: operator.equals('+'), never ==.
    if operator == '+':
        return add(a, b)
    elif operator == '-':
        return subtract(a, b)
    elif operator == '*':
        return multiply(a, b)
    elif operator == '/':
        return divide(a, b)
    else:
        return "Invalid operator. Please use '+', '-', '*', or '/'."

# Purpose: the program's loop: read input, call calculate(), print.
# Where used: the last two lines of the file call it.
# Real world: this read -> process -> print loop is a 'REPL'; Python's
# own prompt (>>>) works the same way.
def main():
    """
    Main function to run the calculator.
    """
    print("Welcome to the Basic Calculator!\n")

    # QUIRK/BUG: how this program quits. The next block reads 'a' with
    # float(). If the text is not a number, the ValueError handler prints
    # Goodbye and breaks. So typing 'q' works only by accident: 'quit',
    # 'abc', or just pressing Enter also exit. A typo ends the program.
    # The prompt says 'q' to quit but the code never looks for 'q'.
    #
    # ALTERNATIVES (quit handling) -- fix in comments only:
    #   1) Check for the quit word BEFORE converting (clear and honest):
    #        raw = input("Enter the first number (or 'q' to quit): ").strip()
    #        if raw.lower() == 'q':
    #            print('Goodbye!')
    #            break
    #        try:
    #            a = float(raw)
    #        except ValueError:
    #            print('Please enter a number or q.')
    #            continue
    #      Verdict: BEST. 'q' quits, typos get re-asked.
    #   2) Keep the original: 'any non-number quits'. Verdict: shortest, but
    #      surprising and unfriendly; fine only for throwaway scripts.
    #   3) A sentinel via a helper: read_number(prompt) returns None on 'q'.
    #      Verdict: good when several prompts need the same rule (also the
    #      second number, line 203, which has no quit option).
    #   4) Catch KeyboardInterrupt so Ctrl+C exits quietly.
    #      Verdict: a nice extra, not a replacement for a clear quit word.
    # Better choice: option 1.
    while True:
        try:
            # input() returns text; .strip() trims spaces; float() converts it, so
            # '3', '3.5' and ' 3 ' all work. Java: Double.parseDouble(s.trim()).
            # A bad value raises ValueError, jumping to the except below.
            a = float(input("Enter the first number (or 'q' to quit): ").strip())
        except ValueError:
            print("Exiting the calculator. Goodbye!")
            break

        # QUIRK: the operator is not checked until calculate() runs (line 208),
        # AFTER the user has also typed a second number. An invalid operator
        # such as '^' wastes that step. Validating it right here would be nicer.
        operator = input("Enter an operator (+, -, *, /): ").strip()

        # Second number: a bad value prints a message and 'continue' restarts
        # the whole loop (the first number must be typed again).
        try:
            b = float(input("Enter the second number: ").strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.\n")
            continue

        result = calculate(a, operator, b)

        # Printing floats: a and b were converted with float(), so 6 + 3 shows as
        # '6.0 + 3.0 = 9.0'. To hide the '.0', format with {a:g} (general format)
        # or {a:.2f} (two decimals). f-strings accept format specs after a colon.
        print(f"Result: {a} {operator} {b} = {result}\n")

# Entry-point guard: run main() only when executed directly.
# Java: stands in for 'public static void main(String[] args)'.
if __name__ == "__main__":
    main()

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of Basic_calculator/main.py by Behdad Bahadivand
# Chegini (@behdad-bahadivand-chegini). Copyright line from LICENSE:
# "Copyright (c) 2024 Behdad Bahadivand Chegini". Licensed under the MIT
# License; full text in LICENSE in this folder. Only comments were added; the
# executable code is unchanged. Study material only, not part of any graded
# submission. Source:
# https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/Basic_calculator/main.py
# =============================================================================
