# =============================================================================
# STUDY COPY (annotated) -- To-Do List (menu-driven, saves to a file)
# =============================================================================
# ATTRIBUTION
#   Original author : Behdad Bahadivand Chegini
#   GitHub username : @behdad-bahadivand-chegini
#   Copyright line  : "Copyright (c) 2024 Behdad Bahadivand Chegini"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects
#   Source folder   : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/tree/main/todolist
#   Source file     : https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/todolist/main.py
#   Snapshot        : commit 98680c4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  A menu-driven task manager. You can view, add, remove and complete tasks.
#  Tasks are loaded from tasks.txt when the program starts and written back
#  when you choose Exit. Run it from the same folder each time (the file path
#  is relative to where you start the program).
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 main.py        # creates/updates tasks.txt in the CURRENT folder
#
# CONCEPTS COVERED
#  - a list of dictionaries (each task is {'task': text, 'completed': bool})
#  - file I/O with 'with open(...)' (context manager), modes 'r' and 'w'
#  - os.path.exists; str.split and str.strip; parsing text back into a bool
#  - menu loop with if / elif / else dispatch on a string choice
#  - enumerate(items, 1) for 1-based numbering; conditional expression
#  - functions that mutate a list passed in; list.pop(index)
#  - chained comparison 1 <= n <= len(tasks); try / except ValueError
#
# PROGRAM FLOW
#  1. main() loads tasks (or starts with an empty list).
#  2. Loop: print menu -> read choice -> call add / remove / complete / display.
#  3. Choosing 5 saves the list to tasks.txt and exits.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================


# Purpose: gives access to os.path.exists() (does this file exist?).
# Where used: load_tasks(), line 95. 'import os.path' loads the os
# module (path helpers live inside it). Modern alternative: pathlib
# (see ALTERNATIVES at line 95).
import os.path

# Purpose: read tasks.txt into a list of dictionaries.
# Where used: main(), line 236, once at start-up.
# File format: one task per line, written as  text||True  or  text||False.
# Real world: every app that 'remembers' data between runs does a
# load-on-start / save-on-exit round trip like this.
# Java: roughly BufferedReader + split + parse into a List<Map<>>.
def load_tasks():
    """
    Loads tasks from tasks.txt if it exists.
    Returns a list of tasks.
    """
    tasks = []
    # ALTERNATIVES (how to store and reload the tasks)
    #   1) Original: custom text format 'task||True', one task per line.
    #      Verdict: easy to read and hand-edit; breaks if a task contains '||'.
    #   2) The csv module (handles quotes and commas for you):
    #        import csv
    #        with open('tasks.csv', newline='') as f:
    #            rows = list(csv.reader(f))
    #      Verdict: good for spreadsheet-style data; still stores everything
    #      as text, so booleans must be parsed.
    #   3) JSON (BEST for a list of dicts):
    #        import json
    #        with open('tasks.json') as f:
    #            tasks = json.load(f)              # read
    #        with open('tasks.json', 'w') as f:
    #            json.dump(tasks, f, indent=2)     # write
    #      Verdict: BEST here. Dicts, lists, text and booleans round-trip with
    #      no parsing code and no separator problems.
    #   4) pathlib for the existence check and reading:
    #        from pathlib import Path
    #        if Path('tasks.txt').exists(): lines = Path('tasks.txt').read_text()
    #      Verdict: the modern, readable file API (works the same on Windows).
    # Why the original choice: it shows file I/O and string parsing from
    # scratch, which is the point of a first project; JSON is the better
    # choice for real use.
    #
    # Check first so a brand-new user (no file yet) gets an empty list rather
    # than a FileNotFoundError crash.
    if os.path.exists('tasks.txt'):
        # 'with open(...) as file:' opens the file and CLOSES it automatically
        # when the block ends, even if an error occurs. Java: try-with-resources.
        # 'r' = read mode. QUIRK (portability): no encoding is given, so Python
        # uses the system default; passing encoding='utf-8' is safer.
        with open('tasks.txt', 'r') as file:
            # 'for line in file' reads one line at a time (each line keeps its '\n').
            for line in file:
                # line.strip() removes the newline; .split('||') cuts the text at every
                # '||' and returns a list, e.g. 'buy milk||False' -> ['buy milk',
                #   'False'].
                task_data = line.strip().split('||')
                # QUIRK/BUG: only lines that split into EXACTLY two parts are kept. A
                #   task
                # whose text contains '||' splits into three parts and is silently
                #   thrown
                # away -- and then lost for good when save_tasks() rewrites the file.
                # Fix: choose a delimiter users cannot type, or use JSON (see line
                #   95).
                if len(task_data) == 2:
                    # Builds one task dictionary and appends it. Files only hold text,
                    #   so
                    # task_data[1] == 'True' turns the text into a real bool (the
                    #   comparison
                    # result is True or False).
                    tasks.append({'task': task_data[0], 'completed': task_data[1] == 'True'})
    return tasks

# Purpose: write the whole list back to tasks.txt.
# Where used: main(), line 282, only when the user chooses Exit.
# QUIRK/BUG (data loss): changes are saved ONLY on Exit. Closing the
# terminal or pressing Ctrl+C loses everything done this session.
# Fix: call save_tasks(tasks) after each add/remove/complete.
# Mode 'w' also empties the file the moment it is opened, so a crash
# mid-write can leave a damaged file; writing to a temp file then
# renaming it is the robust technique.
def save_tasks(tasks):
    """
    Saves tasks to tasks.txt.
    """
    with open('tasks.txt', 'w') as file:
        for task in tasks:
            # f-string: {task['completed']} prints True or False as text; that is
            # what load_tasks() reads back with == 'True'.
            file.write(f"{task['task']}||{task['completed']}\n")

# Purpose: print the numbered task list. Where used: menu option 1
# (line 272), and also at the start of remove_task and
# mark_task_completed so the user can see the numbers.
def display_tasks(tasks):
    """
    Displays all the tasks with their status.
    """
    # Guard clause: handle the empty case first and 'return' early, so the main
    # code below needs no extra indentation. (A bare 'return' gives back None.)
    if not tasks:
        print("\nYour task list is empty!\n")
        return

    print("\nYour Tasks:")
    # enumerate(tasks, 1) pairs each task with a counter that starts at 1, so
    # people see '1.' not '0.'. Compare Java's counted for loop.
    for idx, task in enumerate(tasks, 1):
        # Conditional expression: pick '[x]' if completed else '[ ]'.
        # Java: task.completed ? "[x]" : "[ ]".
        status = '[x]' if task['completed'] else '[ ]'
        print(f"{idx}. {status} {task['task']}")
    print()

# Purpose: ask for text and add a new, not-yet-completed task.
# Where used: menu option 2, line 274.
# Mutation: lists are shared references. tasks.append() changes the list
# that main() owns; no return value needed.
def add_task(tasks):
    """
    Adds a new task to the list.
    """
    task_input = input("\nEnter the task to add: ").strip()
    # Truthiness: an empty string is False, so 'if task_input:' means 'if the
    # user typed something'. strip() above means '   ' counts as empty too.
    if task_input:
        tasks.append({'task': task_input, 'completed': False})
        print("Task added successfully!\n")
    else:
        print("No task entered. Returning to the menu.\n")

# Purpose: remove one task chosen by its displayed number.
# Where used: menu option 3, line 276.
# QUIRK (duplication): this and mark_task_completed() repeat the same
# 'show list, read number, check range, catch ValueError' steps. A helper
# such as ask_task_number(tasks) that returns an index (or None) would
# remove the copy.
def remove_task(tasks):
    """
    Removes a task by its number.
    """
    display_tasks(tasks)
    try:
        task_num = int(input("Enter the number of the task to remove: "))
        # Chained comparison: 1 <= task_num <= len(tasks) reads like maths and
        # is the idiomatic range check (Java: n >= 1 && n <= size).
        if 1 <= task_num <= len(tasks):
            # pop(i) removes the item at position i AND returns it. The '- 1' converts
            # the 1-based number the user sees into the 0-based list position.
            removed_task = tasks.pop(task_num - 1)
            print(f"Removed task: {removed_task['task']}\n")
        else:
            print("Invalid task number.\n")
    # int() raised ValueError for non-numeric text, so the user gets a message
    # instead of a crash. (Compare student_library.py in this series, whose
    # menu calls int(input()) with no try/except and crashes on bad input.)
    except ValueError:
        print("Please enter a valid number.\n")

# Purpose: set a task's 'completed' flag to True.
# Where used: menu option 4, line 278.
# tasks[n - 1]['completed'] = True means: take the task dict at that list
# position, then set its 'completed' key. Java: list.get(i).put(...).
def mark_task_completed(tasks):
    """
    Marks a task as completed.
    """
    display_tasks(tasks)
    try:
        task_num = int(input("Enter the number of the task to mark as completed: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]['completed'] = True
            print("Task marked as completed!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Purpose: load, run the menu loop, save on exit.
# Where used: the last two lines of the file call it.
def main():
    """
    Main function to run the To-Do List application.
    """
    # Data lives in memory in this one list; the functions above receive it as
    # an argument and change it in place.
    tasks = load_tasks()

    while True:
        print("==== To-Do List ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Mark Task as Completed")
        print("5. Exit")
        # The choice is kept as TEXT and compared to '1'..'5' below, so typing 'x'
        # just hits the 'else' branch. No int() means no crash (contrast with
        # programs that do int(input(...)) here).
        choice = input("Select an option (1-5): ").strip()

        # ALTERNATIVES (menu dispatch)
        #   1) Original: if / elif / else chain on the choice text.
        #      Verdict: clearest for five options; Java's if / else if.
        #   2) Dictionary of functions (the menu text and the code in one table):
        #        actions = {'1': display_tasks, '2': add_task, '3': remove_task,
        #                   '4': mark_task_completed}
        #        action = actions.get(choice)
        #        if action: action(tasks)
        #      Verdict: BEST once the menu has more than ~6 items; adding an
        #      option is one line. Exit (5) is handled separately.
        #   3) match/case (Python 3.10+):
        #        match choice:
        #            case '1': display_tasks(tasks)
        #            case '5': save_tasks(tasks); break
        #            case _: print('Invalid choice.')
        #      Verdict: like Java's switch; tidy for flat menus.
        #   4) A list of (label, function) pairs that PRINTS the menu and runs the
        #      chosen item, so the menu text can never disagree with the code.
        #      Verdict: best for large, changing menus or plug-in tools.
        # Why the original choice: obvious to read and debug; option 2 is the
        # pattern to use as menus grow.
        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            remove_task(tasks)
        elif choice == '4':
            mark_task_completed(tasks)
        # Option 5: save, say goodbye, 'break' out of the while loop; main() ends,
        # and so does the program.
        elif choice == '5':
            save_tasks(tasks)
            print("\nSaving tasks and exiting the application. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please select a valid option.\n")

# Entry-point guard: main() runs only when this file is executed directly.
if __name__ == "__main__":
    main()

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of todolist/main.py by Behdad Bahadivand Chegini
# (@behdad-bahadivand-chegini). Copyright line from LICENSE: "Copyright (c)
# 2024 Behdad Bahadivand Chegini". Licensed under the MIT License; full text
# in LICENSE in this folder. Only comments were added; the executable code is
# unchanged. Study material only, not part of any graded submission. Source:
# https://github.com/behdad-bahadivand-chegini/Beginner-Python-Projects/blob/main/todolist/main.py
# =============================================================================
