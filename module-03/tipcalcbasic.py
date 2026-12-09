# Ingram CSC500 - Professor Dr. Joseph Issa
# Module 3 Critial Thinking Assignment - Tip Calculator

TIP_RATE = 18
TAX_RATE = 7


def get_money(prompt):
    """Ask until the user enters a dollar amount greater than zero; return it as a float."""
    while True:
        raw = input(prompt).strip().lstrip("$")
        if not raw.replace(".", "", 1).isdigit():
            print("Please enter a dollar amount using digits, like 12.50.")
            continue
        try:
            amount = float(raw)
        except ValueError:
            print("Please enter a valid dollar amount.")
            continue
        if amount <= 0:
            print("Amount must be greater than zero.")
            continue
        return amount


def main():
    """
    Main function to calculate total with tip and tax.
    """
    print("Welcome to the Tip Calculator!")
    print(f"{TIP_RATE}% gratuity and {TAX_RATE}% tax will be applied to your subtotal.")
    subtotal = get_money("Enter the receipt subtotal amount: $")
    print(f"The {TIP_RATE}% tip on ${subtotal:.2f}: ${subtotal * TIP_RATE / 100:.2f}")
    print(f"The {TAX_RATE}% tax on ${subtotal:.2f}: ${subtotal * TAX_RATE / 100:.2f}")
    print(
        f"Your total with tip and tax is: ${subtotal * (1 + TIP_RATE / 100 + TAX_RATE / 100):.2f}"
    )


if __name__ == "__main__":
    main()
