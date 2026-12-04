"""
Tip Calculator
A simple command-line tool to calculate tips and split the bill among people.
Includes input validation and error handling.
"""


def get_positive_float(prompt: str, allow_zero: bool = False) -> float:
    """Prompt the user for a float value and validate it."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or (value == 0 and not allow_zero):
                print("Error: The value must be greater than zero." if not allow_zero
                      else "Error: The value cannot be negative.")
                continue
            return value
        except ValueError:
            print("Error: Invalid input format. Please enter only numbers (digits), "
                  "without letters or extra symbols.")


def get_positive_int(prompt: str) -> int:
    """Prompt the user for a positive integer value and validate it."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Error: The number of people must be greater than zero "
                      "(cannot divide by zero).")
                continue
            return value
        except ValueError:
            print("Error: Invalid input format. Please enter a whole number "
                  "(digits only, no letters or symbols).")


def main() -> None:
    print("=== Tip Calculator ===")

    # Step 1: Ask the user for the bill amount
    bill = get_positive_float("Enter the bill amount: ")

    # Step 2: Ask the user for the tip percentage
    tip_percent = get_positive_float(
        "Enter the tip percentage (e.g., 10, 15, or 20): ", allow_zero=True
    )

    # Step 3: Ask how many people will split the bill
    people = get_positive_int("How many people are splitting the bill? ")

    # Step 4: Calculate the results
    tip = bill * (tip_percent / 100)
    total = bill + tip
    amount_per_person = total / people

    # Step 5: Display the results
    print("\n--- Results ---")
    print(f"Tip: {tip:.2f}")
    print(f"Total amount: {total:.2f}")
    print(f"Amount per person: {amount_per_person:.2f}")


if __name__ == "__main__":
    main()