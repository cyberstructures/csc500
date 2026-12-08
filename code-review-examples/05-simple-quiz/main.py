# =============================================================================
# STUDY COPY (annotated) -- Simple Quiz Game
# =============================================================================
# ATTRIBUTION
#   Original author : Behdad Bahadivand Chegini
#   GitHub username : @behdad-bahadivand-chegini
#   Copyright line  : "Copyright (c) 2024 Behdad Bahadivand Chegini"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects
#   Source folder   : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/tree/main/quiz_game
#   Source file     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/quiz_game/main.py
#   Snapshot        : commit 98680c4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  Asks five multiple-choice questions (answers a-d), tells you after each
#  one whether you were right, and prints your total and a percentage.
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 main.py
#
# CONCEPTS COVERED
#  - a list of dictionaries as a tiny database
#  - reading dictionary values with d['key']
#  - for ... in enumerate(...) and nested for loops
#  - membership tests with 'in' on a list
#  - accumulating a score (+= 1); returning it from a function
#  - division and percentages; f-strings with nested quotes
#
# PROGRAM FLOW
#  1. main() builds the question data (a list of dicts).
#  2. run_quiz() loops over the questions: print it, read an answer, score it.
#  3. main() turns the score into a percentage and prints the summary.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================


# Purpose: ask every question in 'questions' and return the score.
# Where used: called once from main(), line 178.
# Real world: 'data in, behaviour in a function' is how quiz engines,
# survey tools and flash-card apps are built; the data usually lives in a
# file or database instead of in the code.
# Java: takes a List<Map<String, Object>>; Python's list and dict need no
# generics and hold different types in one dictionary.
def run_quiz(questions):
    """
    Runs the quiz by asking each question to the user.
    """
    score = 0
    # enumerate(questions) yields pairs (position, item): (0, q1), (1, q2)...
    # 'for index, question in ...' unpacks each pair into two names.
    # Java: stands in for 'for (int i = 0; i < n; i++)' when you need the index.
    #
    # ALTERNATIVES (looping with a question number)
    #   1) Original: enumerate(questions) and print index + 1.
    #      Verdict: good; the '+ 1' turns 0-based positions into human numbers.
    #   2) enumerate(questions, 1) -- start counting at 1:
    #        for number, question in enumerate(questions, 1):
    #            print(f'\nQuestion {number}:')
    #      Verdict: BEST. No '+ 1' to forget.
    #   3) for i in range(len(questions)): question = questions[i]
    #      Verdict: the Java-style loop; works but is noisy and the classic
    #      source of off-by-one mistakes. Avoid in Python.
    #   4) Keep a manual counter (n = 0 ... n += 1).
    #      Verdict: needless bookkeeping; enumerate does it for you.
    # Better choice: option 2; the original is still perfectly fine.
    for index, question in enumerate(questions):
        print(f"\nQuestion {index + 1}:")
        # question['question'] reads the value stored under the key 'question'.
        # Java: map.get("question"). A missing key raises KeyError in Python
        # (map.get returns null in Java); use question.get('key') to get None.
        print(question['question'])
        # A second 'for' inside the first: runs once per option (four times) for
        # every question. Lists hold the answer choices in order.
        for option in question['options']:
            print(option)
        # .strip().lower() normalises the typed text, so ' B ' counts as 'b'.
        user_answer = input("Your answer: ").strip().lower()
        # 'x in [list]' asks 'is this value one of these?' (Java: list.contains).
        # Pitfall: do NOT write "user_answer in 'abcd'" -- for a string, 'in'
        # tests substrings, so 'ab', 'bc' and even the empty text '' would pass.
        # Using a tuple or set ('a', 'b', 'c', 'd') is the same idea as the list.
        if user_answer in ['a', 'b', 'c', 'd']:
            # Compares the typed letter with the stored answer letter. The letters
            # also appear inside the option labels ('c) Paris'), so the data has two
            # places to keep in sync; storing the right answer as an index (2) or
            # as the option text would avoid that.
            if user_answer == question['answer']:
                print("\nCorrect!")
                score += 1
            else:
                # An f-string with quotes inside quotes: the outer quotes are double
                #   ("),
                # so single quotes may appear in the text, and the dictionary lookup
                # {question['answer']} uses single quotes too. Before Python 3.12 you
                # could not reuse the OUTER quote type inside the braces.
                print(f"\nIncorrect! The correct answer was '{question['answer']}'.")
        # QUIRK/BUG: an invalid answer (say 'z' or Enter) is not asked again. The
        # question is simply lost with no point. A quiz would normally re-ask.
        # Fix (comments only): wrap the input in a 'while True:' loop that
        # 'break's once user_answer is in ('a','b','c','d').
        else:
            print("\nInvalid choice. Please enter a, b, c, or d.")
    # Hands the finished score back to main(). Without 'return', a function
    # gives back None.
    return score

# Purpose: create the quiz data, run the quiz, report the result.
# Where used: the last two lines of the file call it.
def main():
    """
    Main function to run the Simple Quiz Game.
    """
    print("Welcome to the Simple Quiz Game!")

    # Purpose: the question bank. A list of dictionaries: each dictionary is
    # one question with the same three keys.
    # Where used: passed to run_quiz() (line 178) and counted with len()
    # (line 177).
    # Real world: this is the same shape as JSON data from a web API or a
    # row from a database; learning it here pays off in data work.
    #
    # ALTERNATIVES (how else could the questions be stored?)
    #   1) Original: list of dicts. Verdict: BEST for a beginner; readable;
    #      adding a field (e.g. 'explanation') is easy.
    #   2) List of tuples: ('Capital of France?', ['Berlin', ...], 2)
    #      Verdict: shorter, but you must remember what index 0, 1, 2 mean.
    #   3) A small class or dataclass:
    #        from dataclasses import dataclass
    #        @dataclass
    #        class Question: text: str; options: list; answer: str
    #      Verdict: BEST for bigger programs; typos in names are caught early.
    #   4) Load from a JSON file with json.load():
    #      Verdict: BEST when non-programmers should edit questions; the code
    #      stays unchanged and the data lives in questions.json.
    # Why the original choice: dicts need no new concepts and are easy to
    # read; options 3 and 4 are the natural next steps.
    questions = [
        {
            'question': "What is the capital of France?",
            'options': ['a) Berlin', 'b) London', 'c) Paris', 'd) Madrid'],
            'answer': 'c'
        },
        {
            'question': "Which planet is known as the Red Planet?",
            'options': ['a) Earth', 'b) Mars', 'c) Jupiter', 'd) Venus'],
            'answer': 'b'
        },
        {
            'question': "Who wrote the play 'Romeo and Juliet'?",
            'options': ['a) William Shakespeare', 'b) Charles Dickens', 'c) Mark Twain', 'd) Jane Austen'],
            'answer': 'a'
        },
        {
            'question': "What is the largest mammal in the world?",
            'options': ['a) Elephant', 'b) Blue Whale', 'c) Great White Shark', 'd) Giraffe'],
            'answer': 'b'
        },
        {
            'question': "Which element has the chemical symbol 'O'?",
            'options': ['a) Gold', 'b) Oxygen', 'c) Silver', 'd) Iron'],
            'answer': 'b'
        }
    ]

    # len(questions) is the item count (Java: list.size()). Use it instead of
    # hard-coding 5, so adding a question needs no other edit.
    total_questions = len(questions)
    score = run_quiz(questions)
    # '/' is true division (always a float), so this prints 60.0 not 60.
    # Prefer a format spec: f"{percentage:.0f}%" or round(percentage).
    # QUIRK: if 'questions' were empty, len() is 0 and this line raises
    # ZeroDivisionError. Not an issue with the built-in five, but a real
    # program would guard against it.
    percentage = (score / total_questions) * 100

    print(f"\nYou answered {score} out of {total_questions} questions correctly.")
    print(f"Your score: {percentage}%")

# Entry-point guard: main() runs only when this file is executed directly.
if __name__ == "__main__":
    main()

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of quiz_game/main.py by Behdad Bahadivand Chegini
# (@behdad-bahadivand-chegini). Copyright line from LICENSE: "Copyright (c)
# 2024 Behdad Bahadivand Chegini". Licensed under the MIT License; full text
# in LICENSE in this folder. Only comments were added; the executable code is
# unchanged. Study material only, not part of any graded submission. Source:
# https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/quiz_game/main.py
# =============================================================================
