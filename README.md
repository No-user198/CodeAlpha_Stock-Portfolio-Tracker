# Stock Portfolio Tracker 📈
A simple console-based stock portfolio tracker built in Python that calculates the total investment value of a user's stock holdings based on predefined stock prices.

## 📌 About the Project
This project is part of the **CodeAlpha Python Programming Internship**. It allows users to input stock symbols and quantities, then calculates the total investment value using a hardcoded dictionary of stock prices, with an option to save the summary to a file.

## 🚀 Features
- Displays a list of available stocks and their prices
- Accepts stock symbol and quantity input in flexible formats (e.g., `AAPL 10` or just `AAPL`)
- Supports adding multiple quantities of the same stock across entries
- Validates input (invalid stock symbols, non-numeric or negative quantities)
- Calculates and displays a formatted investment summary (per-stock breakdown + total)
- Optionally saves the summary to a `.txt` file with a timestamp

## 🛠️ Technologies Used
- Python 3
- Built-in `datetime` module (no external libraries required)

## 🧠 Concepts Applied
- Dictionaries
- Input/output handling
- Basic arithmetic operations
- File handling (optional `.txt` export)
- Functions and loops

## 📂 Project Structure
```
CodeAlpha_StockPortfolioTracker/
│
├── stock_portfolio_tracker.py   # Main script
└── README.md                     # Project documentation
```

## ▶️ How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/CodeAlpha_StockPortfolioTracker.git
   ```
2. Navigate to the project folder:
   ```bash
   cd CodeAlpha_StockPortfolioTracker
   ```
3. Run the script:
   ```bash
   python stock_portfolio_tracker.py
   ```

## 🎯 How to Use
1. The available stock symbols and prices are displayed at the start.
2. Enter a stock symbol and quantity (e.g., `AAPL 10`) — or just the symbol, and you'll be asked for the quantity separately.
3. Repeat for as many stocks as you'd like to add.
4. Type `done` when finished entering stocks.
5. View your portfolio summary with per-stock value and total investment.
6. Choose whether to save the summary to `portfolio_summary.txt`.

## 📸 Sample Output
```
==================================================
             STOCK PORTFOLIO SUMMARY
==================================================
Stock   Qty     Price     Value
--------------------------------------------------
AAPL    10      $180      $1800
TSLA    5       $250      $1250
--------------------------------------------------
Total Investment Value: $3050
==================================================
```

## 🔮 Future Improvements
- Fetch live stock prices using a real-time stock market API
- Export summary to CSV or Excel format
- Add a graphical chart of portfolio distribution
- Track profit/loss against purchase price

## 🏆 Internship
This project was completed as part of the **CodeAlpha Python Programming Internship**, which focuses on strengthening Python fundamentals through hands-on projects.

## 📞 Contact
Feel free to reach out or connect for feedback and suggestions!

---
⭐ If you found this project helpful, consider giving it a star on GitHub!
