# FinTrack
Final Project

### Description:

FinTrack is a command-line personal finance application. It reads a user's transaction history from a data file, categorizes spending, tracks budgets per category, flags overspending, reconciles refunds against purchases, and produces human-readable reports.

### Features List:

1. Load transactions from file - Doesn't output anything but reads and parses fetched data from file to program
2. View all transactions - Outputs all transactions found in the specified file in option 1
3. Add a new transaction - Adds a new transaction to the program
4. Category summary - Gets each category's summary for transactions
5. Monthly spending matrix - Outputs a monthly spending matrix which has each category and transactions for every month
6. Set a budget limit - Applies a budget limit 
7. Find refund/purchase matches - Finds transactions that were refunded 
8. Search for a transaction by date - Searches for a transaction 
9. Export report to file - Exports a report to a new file
10. Save session - Saves the current session to a file
11. Load session - Loads a session from a file
12. Quit - Exits the program

### File Formatting

Dates should be entered in the following format:
MM/DD/YYYY

Transactions txt file should be in the following format:

Date, Description, Category, Amount

### Limitations

Not a GUI Program
Incorrect file names will throw an error
Date and Transactions formatting must be proper

### Installation

1. Install Python 3 on your computer
2. Download FinalProject.py
3. Use the template Transactions.txt or make your own
4. Make sure FinalProject.py and the transaction file are in the same directory
5. Run the Python file in the terminal with python3 FinalProject.py or use a Python interpreter

### Screenshots

- **File Transactions** - Demo shows loading data and viewing transactions.
- **Overbudget** - Demo shows category summary with an over-budget flag triggered.
- **Matrix** - Demo shows the monthly matrix.
- **Refund** - Demo shows the two-pointer refund match finding a real pair.
- **Binary Search** - Demo shows the recursive date search returning a correct result.
- **Session** - Demo shows save and successful load of that save.
