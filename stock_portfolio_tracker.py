"""
A simple stock tracker that calculates total investment based on
manually defined (hardcoded) stock prices.

Key Concepts Used: dictionary, input/output, basic arithmetic,
file handling (optional - saves result to a .txt file).
"""

from datetime import datetime


# Hardcoded dictionary of stock prices (in USD)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 175,
    "MSFT": 420,
    "NFLX": 640,
    "META": 480,
}


def show_available_stocks():
    """Display the list of available stocks and their prices."""
    print("\nAvailable Stocks:")
    print("-" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<8} ${price}")
    print("-" * 30)


def get_portfolio():
    """Take stock names and quantities from the user.

    Accepts input in two flexible ways:
      1. Both on one line:  AAPL 10
      2. Symbol only, then asked for quantity separately: AAPL
    """
    portfolio = {}

    print("\nEnter stock symbol and quantity together, e.g.:  AAPL 10")
    print("(Or just the symbol, and you'll be asked for quantity next.)")
    print("Type 'done' when you are finished.\n")

    while True:
        entry = input("Stock (or 'done'): ").strip()

        if entry.lower() == "done":
            break

        if not entry:
            continue

        parts = entry.replace(",", " ").replace("$", " ").split()

        symbol = parts[0].upper()

        if symbol not in STOCK_PRICES:
            print(f">> '{symbol}' not found in our stock list. Try again.\n")
            continue

        # Case 1: quantity was included on the same line (e.g. "AAPL 10")
        if len(parts) >= 2:
            qty_text = parts[1]
        else:
            # Case 2: ask for quantity on the next line
            qty_text = input(f"Quantity of {symbol}: ").strip()

        try:
            quantity = int(qty_text)
            if quantity <= 0:
                print(">> Quantity must be a positive whole number.\n")
                continue
        except ValueError:
            print(">> Please enter a valid whole number for quantity.\n")
            continue

        # Add to existing quantity if the stock was already entered
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f">> Added {quantity} share(s) of {symbol}.\n")

    return portfolio


def calculate_investment(portfolio):
    """Calculate total investment value and per-stock breakdown."""
    breakdown = []
    total = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        breakdown.append((symbol, quantity, price, value))

    return breakdown, total


def display_summary(breakdown, total):
    """Print a formatted summary of the portfolio."""
    print("\n" + "=" * 50)
    print("             STOCK PORTFOLIO SUMMARY")
    print("=" * 50)
    print(f"{'Stock':<8}{'Qty':<8}{'Price':<10}{'Value':<10}")
    print("-" * 50)

    for symbol, quantity, price, value in breakdown:
        print(f"{symbol:<8}{quantity:<8}${price:<9}${value:<9}")

    print("-" * 50)
    print(f"Total Investment Value: ${total}")
    print("=" * 50)


def save_to_file(breakdown, total):
    """Optionally save the portfolio summary to a .txt file."""
    choice = input("\nSave this summary to a file? (y/n): ").lower().strip()

    if choice != "y":
        return

    filename = "portfolio_summary.txt"
    with open(filename, "w") as f:
        f.write("STOCK PORTFOLIO SUMMARY\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 50 + "\n")
        f.write(f"{'Stock':<8}{'Qty':<8}{'Price':<10}{'Value':<10}\n")
        f.write("-" * 50 + "\n")

        for symbol, quantity, price, value in breakdown:
            f.write(f"{symbol:<8}{quantity:<8}${price:<9}${value:<9}\n")

        f.write("-" * 50 + "\n")
        f.write(f"Total Investment Value: ${total}\n")

    print(f">> Summary saved to '{filename}'")


def main():
    print("=" * 50)
    print("           WELCOME TO STOCK PORTFOLIO TRACKER")
    print("=" * 50)

    show_available_stocks()

    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks were added. Exiting program.")
        return

    breakdown, total = calculate_investment(portfolio)
    display_summary(breakdown, total)
    save_to_file(breakdown, total)

    print("\nThank you for using the Stock Portfolio Tracker! 📈")


if __name__ == "__main__":
    main()
