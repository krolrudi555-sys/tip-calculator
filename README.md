# Tip Calculator

A simple command-line Python application that calculates tips, the total bill, and how much each person should pay when splitting the bill.

## Features

*   Calculates tip amount based on a user-defined percentage
*   Calculates the total amount (bill + tip)
*   Splits the total amount among any number of people
*   Input validation:
    *   Rejects non-numeric input (letters, symbols, etc.)
    *   Ensures values are greater than zero
    *   Prevents division by zero when splitting the bill
*   Clear, user-friendly error messages

## Tech Stack

*   Python 3.6+

## How to Run

1.  Make sure you have Python 3 installed.
2.  Clone this repository:
    git clone [https://github.com/krolrudis555-sys/tip-calculator](https://github.com/krolrudi555-sys/tip-calculator)
    cd tip-calculator
3.  Run the script:
    python tip_calculator.py

## Example Usage

=== Tip Calculator ===
Enter the bill amount: 1000
Enter the tip percentage (e.g., 10, 15, or 20): 10
How many people are splitting the bill? 4

--- Results ---
Tip: 100.00
Total amount: 1100.00
Amount per person: 275.00

## Project Structure

tip-calculator/
├── tip_calculator.py   # Main application script
├── README.md           # Project documentation
└── .gitignore          # Files ignored by Git

