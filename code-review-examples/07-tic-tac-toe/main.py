# =============================================================================
# STUDY COPY (annotated) -- Tic-Tac-Toe (two players)
# =============================================================================
# ATTRIBUTION
#   Original author : Behdad Bahadivand Chegini
#   GitHub username : @behdad-bahadivand-chegini
#   Copyright line  : "Copyright (c) 2024 Behdad Bahadivand Chegini"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects
#   Source folder   : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/tree/main/tic_tac_toe
#   Source file     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/tic_tac_toe/main.py
#   Snapshot        : commit 98680c4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  A two-player, take-turns Tic-Tac-Toe in the terminal. Players X and O type
#  a square number 1-9; the program rejects taken squares, announces a win or
#  a draw, and offers a rematch.
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 main.py
#
# CONCEPTS COVERED
#  - a dictionary as the game board (keys '1'..'9', values ' ', 'X', 'O')
#  - dict comprehension: {str(n): ' ' for n in range(1, 10)}
#  - functions that CHANGE a dict passed in (mutable arguments)
#  - list of lists as data (the eight winning lines)
#  - all(...) with a generator expression
#  - conditional expression (A if cond else B) to switch players
#  - nested while loops; 'break' leaves only the innermost loop
#
# PROGRAM FLOW
#  1. Outer loop = one whole game. Inner loop = one turn.
#  2. Each turn: show board -> current player picks a free square -> check win
#  3. -> check draw -> switch player.
#  4. After the game ends: ask for a rematch.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================


# Purpose: print the 3x3 board. Where used: main(), three places (lines
# 189, 195, 207): before each move and at the end of the game.
# Real world: 'render the model' is separate from 'change the model' in
# nearly every UI framework (games, web pages, dashboards).
# Detail: board['1'] reads the value stored under the KEY '1'. The inner
# single quotes are allowed because the f-string's outer quotes are double.
# QUIRK (minor): nine near-identical lookups. A loop over rows would do:
#     for row in ('123', '456', '789'):
#         print(' ' + ' | '.join(board[k] for k in row) + ' ')
def display_board(board):
    """
    Displays the current state of the game board.
    """
    print(f" {board['1']} | {board['2']} | {board['3']} ")
    print("---|---|---")
    print(f" {board['4']} | {board['5']} | {board['6']} ")
    print("---|---|---")
    print(f" {board['7']} | {board['8']} | {board['9']} ")

# Purpose: ask one player for a square and place their mark. Loops until
# the move is legal. Where used: main(), line 190, once per turn.
# Real world: 'prompt until valid' is the standard pattern for any
# interactive input (forms, CLIs, game moves).
# Mutation: 'board' is the SAME dictionary main() owns, not a copy, so
# 'board[choice] = player' changes the caller's board (Java: object
# references behave the same way). That is why this function needs no
# 'return'.
# QUIRK (naming): the name 'player_input' hides that the function also
# WRITES to the board; 'get_move_and_place' would be more honest.
def player_input(player, board):
    """
    Prompts the current player to choose a position on the board.
    """
    while True:
        choice = input(f"\nPlayer {player}, choose your move (1-9): ").strip()
        # Two checks joined by 'and': the text must be a key of the board ('1'-'9')
        # AND that square must still be empty (' '). 'choice in board' tests dict
        # KEYS. Because the keys are strings, the typed text can be used as-is,
        # with no int() conversion and no crash on bad input like 'x'.
        # The 'else' on line 93 is optional after a 'break'; kept for clarity.
        if choice in board and board[choice] == ' ':
            board[choice] = player
            break
        else:
            print("Invalid move. Please try again.")

# Purpose: decide whether the given mark owns a full line.
# Where used: main(), line 193, right after each move.
#
# ALTERNATIVES (checking for a win)
#   1) Original: list of all 8 winning lines + all(...) on each.
#      Verdict: BEST for beginners; the data is the rules, so no clever
#      index maths to get wrong.
#   2) One-liner with any():
#        return any(all(board[p] == mark for p in line)
#                   for line in win_conditions)
#      Verdict: identical logic, shorter; fine once any/all are familiar.
#   3) Index maths on a list-of-9 board (rows, columns, diagonals via
#      steps of 1, 3, 4, 2).
#      Verdict: no table needed but hard to read and easy to get wrong.
#   4) 'Magic square' trick: assign 2 7 6 / 9 5 1 / 4 3 8 so any winning
#      line sums to 15. Verdict: elegant puzzle; poor readability.
# Why the original choice: spelling the lines out is slightly longer but
# impossible to misread. Option 2 is a good tidy-up.
def check_win(board, mark):
    """
    Checks if the given mark has won the game.
    """
    # A list of lists: each inner list is one winning line (three keys).
    # Rebuilt on every call; making it a module-level constant would avoid
    # re-creating it (win_conditions = [...] outside the function).
    win_conditions = [
        ['1', '2', '3'],  # Top row
        ['4', '5', '6'],  # Middle row
        ['7', '8', '9'],  # Bottom row
        ['1', '4', '7'],  # Left column
        ['2', '5', '8'],  # Middle column
        ['3', '6', '9'],  # Right column
        ['1', '5', '9'],  # Diagonal from top-left
        ['3', '5', '7']   # Diagonal from top-right
    ]
    # all(iterable) is True only when EVERY item is truthy. The argument is a
    # generator expression: for each pos in the line, test board[pos] == mark.
    # Java: like stream().allMatch(...). Returns early at the first False.
    # The 'return True' inside the loop exits the whole function immediately;
    # 'return False' on the last line runs only if no line matched.
    for condition in win_conditions:
        if all(board[pos] == mark for pos in condition):
            return True
    return False

# Purpose: is the board full? Where used: main(), line 205.
# board.values() gives all squares; the draw test is only valid AFTER the
# win test (a full board that is also a win must count as a win).
def check_draw(board):
    """
    Checks if the game is a draw.
    """
    return all(space != ' ' for space in board.values())

# Purpose: run games (outer loop) and turns (inner loop).
# Where used: the last two lines of the file call it.
def main():
    """
    Main function to run the Tic-Tac-Toe game.
    """
    print("Welcome to Tic-Tac-Toe!\n")
    print("Player 1 (X)  -  Player 2 (O)\n")

    # Outer loop: one pass = one complete game; it only ends when the players
    # decline a rematch (see line 218).
    while True:
        # Purpose: create a fresh empty board for each new game.
        # Where used: 'board' is passed to display_board, player_input,
        # check_win and check_draw below.
        #
        # ALTERNATIVES (representing the board)
        #   1) Original: dict with string keys '1'..'9'.
        #        {str(num): ' ' for num in range(1, 10)}
        #      A dict comprehension; range(1, 10) stops BEFORE 10. Verdict: BEST
        #      for this input style, since typed text is already a string key.
        #   2) List of nine cells: board = [' '] * 9
        #      then int(choice) - 1 as the index. Verdict: compact, but needs
        #      int() (crash risk) and range checks.
        #   3) List of three rows: board = [[' '] * 3 for _ in range(3)]
        #      Verdict: BEST if the program will ever ask for row and column.
        #      (Never write [[' '] * 3] * 3: that makes three links to ONE row.)
        #   4) A small Board class with methods place(), is_win(), is_full().
        #      Verdict: BEST when the program grows (AI, undo, GUI).
        # Why the original choice: it matches how people type moves and keeps the
        # code short; option 4 is the natural step up.
        board = {str(num): ' ' for num in range(1, 10)}
        # X always starts. Strings can be compared and stored like any value.
        current_player = 'X'

        # Inner loop: one pass = one turn. 'break' (lines 203 and 209) leaves
        # THIS loop only, and then control reaches the rematch question.
        while True:
            print("\nCurrent Board:")
            display_board(board)
            player_input(current_player, board)

            # Win first, then draw: order matters (see check_draw).
            if check_win(board, current_player):
                print("\nCurrent Board:")
                display_board(board)
                # QUIRK (style): the lines that reprint the board are repeated on the
                #   win
                # path and the draw path (and again at the top of every turn).
                # Restructuring so the board prints once per turn, then checking for a
                #   win
                # or draw, avoids the copy-paste.
                print(f"\nPlayer {current_player} wins! Congratulations!")
                break

            if check_draw(board):
                print("\nCurrent Board:")
                display_board(board)
                print("\nIt's a draw!")
                break

            # Conditional expression: pick one of two values. Java: cond ? 'O' : 'X'.
            # Python reads left to right: 'O' if current_player == 'X' else 'X'.
            # Switch player
            current_player = 'O' if current_player == 'X' else 'X'

        # Rematch question; anything except 'yes' ends the program. Since this
        # 'break' is in the OUTER loop, it quits the whole program.
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
            print("Thank you for playing Tic-Tac-Toe! Goodbye!")
            break

# Entry-point guard: main() runs only when this file is executed directly.
if __name__ == "__main__":
    main()

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of tic_tac_toe/main.py by Behdad Bahadivand Chegini
# (@behdad-bahadivand-chegini). Copyright line from LICENSE: "Copyright (c)
# 2024 Behdad Bahadivand Chegini". Licensed under the MIT License; full text
# in LICENSE in this folder. Only comments were added; the executable code is
# unchanged. Study material only, not part of any graded submission. Source:
# https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/tic_tac_toe/main.py
# =============================================================================
