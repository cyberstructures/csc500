# =============================================================================
# STUDY COPY (annotated) -- BankAccount class (class + methods demo)
# =============================================================================
# ATTRIBUTION
#   Original author : OOP Examples Repository (as named in the LICENSE)
#   GitHub username : @ascherj
#   Copyright line  : "Copyright (c) 2025 OOP Examples Repository"
#                     (quoted from the LICENSE file)
#   Source repo     : https://github.com/ascherj/oop
#   Source folder   : https://github.com/ascherj/oop
#   Source file     : https://github.com/ascherj/oop/blob/main/bank_account.py
#   Snapshot        : commit b25ccc4 on branch main, retrieved 2026-12-05
#   License         : Licensed under the MIT License; full text in
#                     LICENSE in this folder.
#   Annotations added for study; code unchanged.
#
# WHAT IT DOES
#  Defines a BankAccount class (a blueprint for account objects) with deposit,
#  withdraw, interest, close and balance methods plus a text description
#  (__str__). The block at the bottom is a scripted demo: it creates one
#  account, runs a few transactions and prints the results. There is no
#  menu and no typing needed.
#
# HOW TO RUN (Python 3, standard library only, no installs)
#  python3 bank_account.py
#  # or, to reuse the class elsewhere:  from bank_account import BankAccount
#
# CONCEPTS COVERED
#  - class, __init__ (the constructor), self, attributes
#  - default parameter values (initial_balance=0.0)
#  - methods that validate input and return True/False
#  - __str__ (what print(obj) shows); docstrings in Google style
#  - f-string format specs: {amount:.2f} and {rate*100:.2f}
#  - 'if __name__ == "__main__":' demo block; the camelCase vs snake_case issue
#
# PROGRAM FLOW
#  1. Python reads the class definition (creates nothing yet).
#  2. The demo block builds ONE account: BankAccount('ACC001', ...).
#  3. It deposits, withdraws, adds interest, closes the account, then tries
#  4. to deposit again (which is refused).
#
# HOW TO READ THE ANNOTATIONS
#  Purpose / Where used : what a function or section does and where it is called.
#  ALTERNATIVES         : other ways to write the same thing, as commented-out
#                         code with a one-line verdict on when to pick each.
#  QUIRK/BUG            : a real weakness in the original, with the fix described.
#  Java:                : a comparison to Java where it helps.
#  Every line that is not a comment is exactly the original author's code.
# =============================================================================

# Purpose: a CLASS is a blueprint; each BankAccount(...) call builds a
# separate OBJECT with its own balance, holder, and so on.
# Where used: instantiated once in the demo at the bottom (line 318);
# in a real program, a bank has thousands of these objects.
# Real world: classes model 'things with data and behaviour': accounts,
# users, orders, cart items, ML models. (The shopping-cart portfolio
# uses the same ideas.)
# Java: 'class BankAccount { ... }' but with no access modifiers, no
# field declarations at the top, and no 'new' when you create one.
#
# ALTERNATIVES (how else could this data be modelled?)
#   1) Original: a hand-written class with __init__ and methods.
#      Verdict: BEST for learning; every piece is visible.
#   2) @dataclass: Python writes __init__, __repr__ and __eq__ for you:
#        from dataclasses import dataclass
#        @dataclass
#        class BankAccount:
#            account_number: str
#            account_holder: str
#            balance: float = 0.0
#            interest_rate: float = 0.0
#            is_active: bool = True
#      Verdict: BEST for data-heavy classes; the methods are added as before.
#   3) A plain dict: account = {'number': 'ACC001', 'balance': 1000.0}
#      Verdict: fine for quick scripts, but no rules (nothing stops a
#      negative deposit) and typos in keys become runtime errors.
#   4) NamedTuple: immutable record, e.g. a statement line item.
#      Verdict: wrong tool here because an account's balance must change.
# Why the original choice: it teaches the mechanics. In production code the
# dataclass (option 2) plus Decimal for money is the common shape.
class BankAccount:
    """
    A class to represent a bank account with basic banking operations.

    Attributes:
        accountNumber (str): A unique identifier for the account
        balance (float): The current amount of money in the account
        accountHolder (str): The name of the person who owns the account
        interestRate (float): The annual interest rate (e.g., 0.02 for 2%)
        isActive (bool): Whether the account is currently active
    """

    # Purpose: the CONSTRUCTOR. Python calls __init__ automatically when you
    # write BankAccount(...), to set up the new object's attributes.
    # Where used: line 318, with all four values supplied.
    # 'self' is the object being built (Java: 'this'), but Python makes you
    # list it explicitly as the first parameter of every method; you do NOT
    # pass it when calling.
    # Defaults: 'initial_balance=0.0' means the argument is optional (Java would
    # use constructor overloading). The two defaults are floats.
    # QUIRK (naming): parameters are snake_case (account_number) but attributes
    # are camelCase (accountNumber). Python's style guide (PEP 8) uses
    # snake_case for both: self.account_number. Use one style per project.
    def __init__(self, account_number, account_holder, initial_balance=0.0, interest_rate=0.0):
        """
        Initialize a new BankAccount instance.

        Args:
            account_number (str): Unique identifier for the account
            account_holder (str): Name of the account owner
            initial_balance (float): Starting balance (default: 0.0)
            interest_rate (float): Annual interest rate (default: 0.0)
        """
        # 'self.name = value' creates an attribute (a variable stored INSIDE the
        # object). There are no declarations: attributes come into existence the
        # first time they are assigned (conventionally, all inside __init__).
        # Nothing is private; a leading underscore (self._balance) is only a hint
        # to other programmers (Java: no 'private' keyword here).
        # QUIRK (validation): nothing checks the starting balance or the interest
        # rate, so a negative opening balance is accepted.
        self.accountNumber = account_number
        self.balance = initial_balance
        self.accountHolder = account_holder
        self.interestRate = interest_rate
        self.isActive = True

    # Purpose: add money if the account is open and the amount is positive.
    # Where used: demo, lines 328 and 341. Real world: every payment,
    # wallet and point system validates before changing a balance.
    # Returns True on success, False otherwise, so callers can react.
    # QUIRK (design): the method both DECIDES and PRINTS. In real software,
    # methods usually only return a result or raise an exception, and the
    # calling layer (screen, web page, logger) chooses what to show. Mixing
    # them makes the class hard to test and impossible to reuse in a GUI.
    # Fix (comments only): 'raise ValueError("Deposit amount must be
    # positive")' instead of print + return False.
    def deposit(self, amount):
        """
        Adds money to the balance.

        Args:
            amount (float): Amount to deposit

        Returns:
            bool: True if deposit successful, False otherwise
        """
        # 'not' flips a boolean (Java: !). A closed account refuses everything.
        if not self.isActive:
            print("Account is closed. Cannot perform transactions.")
            return False

        # Rejects zero and negative amounts. QUIRK: a non-number such as '5' (text)
        # would crash here with TypeError (str vs int comparison); the code does
        # not check types.
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False

        # '+=' adds in place. QUIRK (money): floats cannot store most decimals
        # exactly (0.1 + 0.2 is 0.30000000000000004). For money use
        # decimal.Decimal or whole cents stored in an int.
        self.balance += amount
        # f-string with a format spec: {amount:.2f} means 'show as a fixed-point
        # number with 2 decimals' (500 -> 500.00). The '$' just before the brace is
        # ordinary text, NOT part of the syntax. Java: String.format("%.2f", x).
        print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
        return True

    # Purpose: remove money if the account is open, the amount is positive and
    # the balance covers it. Where used: demo, line 329.
    # Same shape as deposit(): three guard checks (each 'if ... return False'),
    # then the change. Guard clauses like this keep the 'happy path' flat and
    # readable (no deep nesting). Checking 'enough funds' before subtracting
    # is the whole point of this method.
    def withdraw(self, amount):
        """
        Removes money from the balance if sufficient funds are available.

        Args:
            amount (float): Amount to withdraw

        Returns:
            bool: True if withdrawal successful, False otherwise
        """
        if not self.isActive:
            print("Account is closed. Cannot perform transactions.")
            return False

        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False

        # Insufficient funds check: refuses to overdraw. Real accounts add an
        # overdraft limit here; the rule is a single comparison.
        if amount > self.balance:
            print("Insufficient funds.")
            return False

        self.balance -= amount
        print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
        return True

    # Purpose: add one period of interest (balance * rate) to the balance.
    # Where used: demo, line 334. Real world: scheduled jobs (monthly
    # interest, subscription fees) call a method like this.
    # QUIRK (naming): 'calculateInterest' actually APPLIES the interest, not
    # just calculates it. A better name is apply_interest (snake_case).
    # It returns nothing (None) when closed, but also nothing when it works,
    # unlike deposit/withdraw which return True/False.
    def calculateInterest(self):
        """
        Calculates and adds interest to the balance based on the interest rate.
        """
        if not self.isActive:
            print("Account is closed. Cannot calculate interest.")
            return

        # 0.02 stored as a fraction means 2%. Multiplying a float by a float
        # gives a float.
        interest = self.balance * self.interestRate
        self.balance += interest
        print(f"Interest calculated: ${interest:.2f}. New balance: ${self.balance:.2f}")

    # Purpose: mark the account closed so later transactions are refused.
    # Where used: demo, line 338. Real world: 'soft delete' flags like
    # is_active are how most systems 'delete' users and accounts, because
    # records must be kept for audits.
    # QUIRK (design): closing succeeds even when money is still in the account,
    # and a closed account can still report its balance.
    def closeAccount(self):
        """
        Sets isActive to false and prevents further transactions.
        """
        self.isActive = False
        print(f"Account {self.accountNumber} has been closed.")

    # Purpose: return the balance. Where used: demo, line 330.
    # QUIRK (style): 'getXxx' methods are a Java habit. In Python, callers
    # simply read the attribute (account.balance). If you later need a rule
    # (for example, round or compute it) you can switch to a property without
    # changing any calling code:
    #     @property
    #     def balance(self): return self._balance
    # Python favours simple public attributes plus @property when needed.
    def getBalance(self):
        """
        Returns the current balance.

        Returns:
            float: Current account balance
        """
        return self.balance

    # Purpose: __str__ controls what print(account) and str(account) show.
    # Where used: demo, line 322, where print(account) calls it for you.
    # Java: the same job as toString(). Python has two versions: __str__ is for
    # humans; __repr__ is for developers (the unambiguous text you see in the
    # debugger and in lists of objects).
    #
    # ALTERNATIVES (building a multi-line description)
    #   1) Original: adjacent f-strings inside ( ... ) -- Python glues string
    #      literals that sit next to each other, no '+' needed.
    #      Verdict: readable; the parentheses make the 'return' span lines.
    #   2) Build a list and join with newlines:
    #        lines = [f'Account Number: {self.accountNumber}', ...]
    #        return '\n'.join(lines)
    #      Verdict: BEST when lines are conditional or built in a loop.
    #   3) One triple-quoted f-string:
    #        return f'''Account Number: {self.accountNumber}
    #        Balance: ${self.balance:.2f}'''
    #      Verdict: looks like the output, but indentation inside the string
    #      leaks into the text (use textwrap.dedent). Easy to get wrong.
    #   4) Add a __repr__ for developers:
    #        def __repr__(self):
    #            return f'BankAccount({self.accountNumber!r}, {self.balance})'
    #      Verdict: a good habit alongside __str__ (see CoffeeMaker in the same
    #      repo, which defines both).
    # Why the original choice: it is plain and matches the printed layout;
    # option 4 is an addition, not a replacement.
    def __str__(self):
        """
        String representation of the BankAccount.

        Returns:
            str: Formatted account information
        """
        # Conditional expression: 'Active' if self.isActive else 'Closed'
        # (Java: self.isActive ? "Active" : "Closed"). Used so the text reads
        # nicely instead of True/False.
        status = "Active" if self.isActive else "Closed"
        # 'self.interestRate*100:.2f' on the Interest Rate line below computes inside
        # the braces (0.02 -> 2.00) and then formats the result. Any expression
        # may appear inside {}.
        return (f"Account Number: {self.accountNumber}\n"
                f"Account Holder: {self.accountHolder}\n"
                f"Balance: ${self.balance:.2f}\n"
                f"Interest Rate: {self.interestRate*100:.2f}%\n"
                f"Status: {status}")


# Purpose: a demo that runs only when you execute this file directly
# ('python3 bank_account.py'). If another file does 'from bank_account
# import BankAccount', Python skips this block, so the class can be reused
# without the demo running.
# Where used: the entry point of the script. Java: plays the role of a
# 'main' method (Python does not require one).
# Real world: every reusable Python module keeps its demo/test code here.
# Walkthrough of the demo: create the account -> print it -> deposit 500
# -> withdraw 200 -> read balance -> add interest -> close -> deposit
# (refused because the account is closed).
# Example usage
if __name__ == "__main__":
    # Create a new bank account
    # Creates the object: BankAccount(...) runs __init__ with these values:
    # account_number='ACC001', account_holder='John Doe', initial_balance=1000.0,
    # interest_rate=0.02. No 'new' keyword. 'account' is now a reference to
    # the object (like a Java variable holding an object reference).
    account = BankAccount("ACC001", "John Doe", 1000.0, 0.02)

    # Display account info
    print("Initial Account Information:")
    print(account)
    print()

    # Perform some transactions
    # Method calls use dot syntax: account.deposit(500). Python passes 'account'
    # as 'self' automatically. 500 is an int; the method accepts any number.
    account.deposit(500)
    account.withdraw(200)
    print(f"Current balance: ${account.getBalance():.2f}")
    print()

    # Calculate interest
    account.calculateInterest()
    print()

    # Close account
    account.closeAccount()

    # Try to perform transaction on closed account
    account.deposit(100)

# =============================================================================
# ATTRIBUTION NOTE
# This is a study copy of bank_account.py by OOP Examples Repository (as named
# in the LICENSE) (@ascherj). Copyright line from LICENSE: "Copyright (c) 2025
# OOP Examples Repository". Licensed under the MIT License; full text in
# LICENSE in this folder. Only comments were added; the executable code is
# unchanged. Study material only, not part of any graded submission. Source:
# https://github.com/ascherj/oop/blob/main/bank_account.py
# =============================================================================
