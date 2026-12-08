# =============================================================================
# STUDY COPY (annotated) -- Student Library (two classes + a numbered menu)
# =============================================================================
# ATTRIBUTION
#   Original author : Chirag Dhawan
#   GitHub username : @chiragdhawan07
#   Copyright line  : "Copyright (c) 2025 Chirag Dhawan"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/chiragdhawan07/student-library-oop
#   Source folder   : https://github.com/chiragdhawan07/student-library-oop
#   Source file     : https://github.com/chiragdhawan07/student-library-oop/blob/main/student_library.py
#   Snapshot        : commit 25651b3 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  A tiny terminal library. A Library object holds a list of book titles; a
#  Student object asks the user which book to borrow or return. A numbered
#  menu lets you list the books, borrow one, return one, or exit.
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 student_library.py
#  (Type the book title exactly as listed, e.g. Python Notes.)
#
# CONCEPTS COVERED
#  - defining two classes that cooperate (Library, Student)
#  - __init__ and self; attributes; instance methods
#  - list operations: 'in', remove, append; looping over a list
#  - nested calls: library.borrowBook(student.requestBook())
#  - a while loop menu with if / elif / else; exit()
#  - triple-quoted strings; f-strings vs string concatenation
#
# PROGRAM FLOW
#  1. Create one Library (4 titles) and one Student.
#  2. Loop forever: print the menu, read a number.
#  3. 1 = list books, 2 = ask which title to borrow and remove it from the list,
#  4. 3 = ask which title to return and add it back, 4 = say goodbye and exit.
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================

# Purpose: a Library OBJECT keeps the list of books that are on the shelf
# and offers the actions that change it: show, lend, take back.
# Where used: ONE instance, 'centraLibrary', is created on line 189; its
# methods are called from the menu (lines 247, 255, 262).
# Real world: this 'object that owns some data + the functions that touch
# that data' idea is how inventory, cart, booking and account code is
# structured (the shopping-cart portfolio follows the same idea).
# Java: like 'class Library { private List<String> books; ... }' with no
# access modifiers and with 'self' instead of 'this'.
# Define a Library class to manage the collection of books
class Library:
    # Initialize the library with a list of books
    # Purpose: the constructor. Stores the starting list of titles.
    # Where used: line 189 calls Library([...]) which runs this automatically.
    # 'self' = the object being created (Java: this); it is listed
    # explicitly in every method but NOT passed when you call.
    # QUIRK/BUG (aliasing): self.books is the SAME list object the caller
    # passed in, not a copy. If the caller keeps its own variable for that
    # list, borrowing changes the caller's list too. Fix: self.books =
    # list(listOfBooks) makes a private copy.
    # QUIRK (style): 'listOfBooks' is camelCase; Python's style (PEP 8) is
    # snake_case: list_of_books. Method names such as displayAvailableBooks
    # should likewise be display_available_books.
    def __init__(self, listOfBooks):
        self.books = listOfBooks

    # Display all available books in the library
    # Purpose: print every title that is currently on the shelf.
    # Where used: menu option 1, line 247.
    # Real world: 'list what we have' is the first feature of every inventory
    # or catalogue app.
    def displayAvailableBooks(self):
        print("Books present in this library are: ")
        for book in self.books: 
            # String concatenation with '+': both sides must be text. An f-string
            # (f" *{book}") is the modern style and also works for numbers.
            # Java: the same '+' concatenation, same rule.
            print(" *" + book)

    # Purpose: lend a book if it is on the shelf (remove it from the list),
    # otherwise say it is unavailable.
    # Where used: menu option 2, line 255. Returns True or False; the menu
    # ignores the result, but a GUI or a test could use it.
    #
    # ALTERNATIVES (shelf data structure and matching rule)
    #   1) Original: list of titles, exact-match 'in' test, list.remove().
    #      Verdict: BEST for a first lesson: three lines, easy to trace.
    #   2) Case-insensitive matching (users type 'python notes'):
    #        wanted = bookName.casefold()
    #        for title in self.books:
    #            if title.casefold() == wanted: self.books.remove(title); ...
    #      Verdict: BEST usability upgrade; keep the stored titles untouched.
    #   3) A set of titles: self.books = set(...); 'in' and remove() are
    #      both instant and duplicates are impossible.
    #      Verdict: BEST if order and copies do not matter; loses the listing
    #      order (sorted(self.books) restores it).
    #   4) A dict title -> copies_available:
    #        if self.books.get(bookName, 0) > 0: self.books[bookName] -= 1
    #      Verdict: BEST for a real library with several copies; the next step
    #      is a Book class (title, author, isbn, available).
    # Why the original choice: a list is the simplest container to explain;
    # option 4 is how you would grow it.
    # QUIRK: matching is exact and case-sensitive, so 'python notes' or
    # 'Python notes' is reported as 'not available'. Also 'in' and
    # remove() scan the list from the start (fine for 4 books).
    # The 30-day message promises a due date, but nothing tracks one.
    # Allow a student to borrow a book if available
    def borrowBook(self, bookName):
        if bookName in self.books:
            print(f"You have been issued {bookName}. Please keep it safe and return it within 30 days")
            self.books.remove(bookName)
            return True
        else:
            print("Sorry, This book is either not available or has already been issued to someone else. Please wait until the book is available")
            return False

    # Add a returned book back to the library's list
    # Purpose: put a returned title back on the shelf.
    # Where used: menu option 3, line 262.
    # QUIRK/BUG (no validation): the method accepts ANY text. You can
    # 'return' a book that was never borrowed (it appears in the list),
    # return the same book twice (duplicate entries), or add a typo like
    # 'Pythn Notes'. Fix: keep a record of borrowed titles (a set), and in
    # returnBook() only accept a title found in that set, remove it from the
    # set, then append it to the shelf. Return True/False like borrowBook().
    # QUIRK (naming): Student also has a method named returnBook (line 171).
    # That is legal because they belong to different classes, but one asks
    # the user a question while this one changes the shelf; the names invite
    # confusion.
    def returnBook(self, bookName):
        self.books.append(bookName)
        print("Thanks for returning this book! Hope you enjoyed reading it. Have a great day ahead!")

# Purpose: represents the person at the desk; here it only asks the user
# for book titles. Where used: one instance, 'student', created on line
# 191; its methods are called inside the menu (lines 255 and 262).
# DESIGN NOTE: a richer Student would hold data: name, a list of borrowed
# books, a borrowing limit. This class has no __init__ and no data of its
# own, so it is really an input helper. That is fine for a first example;
# it is also why borrowing is not tied to any particular student.
# Real world: separating 'who is asking' from 'what the system does' is the
# first step toward user accounts.
# Define a Student class to request and return books
class Student: 
    # Request a book from the library
    # Purpose: ask which title to borrow and hand it back to the caller.
    # Where used: menu option 2, line 255 (its result goes straight into
    # borrowBook).
    # QUIRK (style): 'self.book = ...' creates a NEW attribute in a method
    # rather than in __init__ (linters warn 'attribute defined outside
    # __init__'). The stored value is never used again.
    # Simplest form: 'return input(...)' with no stored attribute (add .strip()
    # to forgive stray spaces). Cleaner still: keep input() out of the class
    # and let the menu code ask, then pass the title in, so the classes can be
    # tested and reused in a GUI.
    def requestBook(self):
        self.book = input("Enter the name of the book you want to borrow: ")
        return self.book
        
    # Return a previously borrowed book to the library
    # Purpose: ask which title to return and hand it back. Where used:
    # menu option 3, line 262. Same structure as requestBook above.
    def returnBook(self):
        self.book = input("Enter the name of the book you want to return: ")
        return self.book
         
# Purpose: the demo program itself: build the objects, then run the menu.
# The 'if __name__ == "__main__":' guard means this part runs only when you
# execute the file directly, not when another file imports the classes.
# Java: plays the role of 'public static void main'. Python does not
# require a main function; here the code sits directly inside the guard
# (wrapping it in 'def main():' would be a tidier habit).
# Main program logic
if __name__ == "__main__":
    # Create a Library object with a list of available books
    # Creates the Library object by calling the class like a function:
    # Library([...]) runs __init__ with that list. No 'new' keyword (Java:
    # new Library(...)). The square brackets build a list literal on the spot.
    # QUIRK (typo): the name 'centraLibrary' is probably meant to be 'central';
    # PEP 8 would also write it central_library (snake_case).
    centraLibrary = Library(["Algorithms", "Django", "Clrs", "Python Notes"])
    # Create a Student object
    student = Student()
    
    # Continuous loop to interact with the user
    # QUIRK (style): 'while(True):' -- the parentheses are a Java habit and are
    # not needed; Python writes 'while True:'. 'True' and 'False' are
    # capitalised. Same behaviour either way.
    while(True):
        # Show the main menu to the user
        # QUIRK/BUG (two small ones): (1) this menu text is rebuilt on every loop
        # pass; assign it once ABOVE the while loop. (2) The triple-quoted string
        # keeps the leading spaces of its lines, so the menu prints indented by
        # eight spaces; that is why it looks slightly off in the terminal.
        # Triple quotes (''' or """) let a string span several lines, and '\n' at
        # the start adds a blank line. (No comment can be placed inside the string
        # without becoming part of it, so notes sit here instead.)
        welcomeMsg = '''\n ====== Welcome to Central Library ======
        Please choose an option:
        1. List all the books
        2. Request a book
        3. Add/Return a book
        4. Exit the Library
        '''
        # print(welcomeMsg) shows the menu. Nothing is read yet.
        print(welcomeMsg)
        
        # Ask the user to choose an option
        # QUIRK/BUG (crash): int(input(...)) raises ValueError if the user types
        # anything that is not a whole number (try: x, 1.5, or just Enter). The
        # program stops with a traceback. The variable name 'a' also says nothing;
        # 'choice' would explain itself.
        #
        # ALTERNATIVES (reading and dispatching the menu choice)
        #   1) Original: int(input()) then if / elif on numbers.
        #      Verdict: simplest to write, but one bad keystroke ends the program.
        #   2) Wrap it in try/except ValueError and 'continue':
        #        try:
        #            choice = int(input('Enter a choice: '))
        #        except ValueError:
        #            print('Please type a number from 1 to 4.')
        #            continue
        #      Verdict: BEST minimal fix; keeps the rest of the code unchanged.
        #   3) Do not convert: choice = input('Enter a choice: ').strip() and
        #      compare with '1', '2', '3', '4' (08-todo-list does exactly this).
        #      Verdict: BEST for menus; no crash path at all.
        #   4) Dictionary dispatch:
        #        actions = {'1': list_books, '2': borrow, '3': give_back}
        #        action = actions.get(choice)
        #        if action: action()
        #        else: print('Invalid Choice!')
        #      Verdict: BEST once the menu grows; each option is one table row.
        # Better choice: option 3 or 2 (option 2 if you want to keep numbers).
        a = int(input("Enter a choice: "))
        # The menu chain: exactly one branch below runs per loop pass. Java:
        # if / else if / else, or a switch.
        if a == 1:
            # Show list of all available books
            centraLibrary.displayAvailableBooks()
            
        # Option 2: nested calls. Python runs the INNER call first:
        # student.requestBook() asks the user and returns the title; that text is
        # then passed to centraLibrary.borrowBook(...). Java evaluates it the same
        # way. The True/False that borrowBook returns is ignored.
        elif a == 2:
             # Borrow a book from the library
            centraLibrary.borrowBook(student.requestBook())
            
        # Option 3 (return): same nesting. Student.returnBook() only asks for a
        # title; Library.returnBook(...) does the real work (see the QUIRK at
        # line 138 about missing validation).
        elif a == 3:
            # Return a previously borrowed book
            centraLibrary.returnBook(student.returnBook())
            
        # Option 4: leave. QUIRK (style): exit() is a helper meant for the
        # interactive prompt (it comes from the 'site' module and may be missing
        # in packaged programs). In scripts use 'break' to leave the loop (the
        # program then ends normally) or sys.exit() after 'import sys'.
        elif a == 4:
             # Exit the program
            print("Thanks for choosing Central Library. Have a great day ahead!")
            exit()
            
        # Anything other than 1-4 prints this and the menu is shown again.
        else:
            # Handle invalid input
            print("Invalid Choice!")

        

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of student_library.py by Chirag Dhawan
# (@chiragdhawan07). Copyright line from LICENSE: "Copyright (c) 2025 Chirag
# Dhawan". Licensed under the MIT License; full text in LICENSE in this
# folder. Only comments were added; the executable code is unchanged. Study
# material only, not part of any graded submission. Source:
# https://github.com/chiragdhawan07/student-library-oop/blob/main/student_library.py
# =============================================================================
