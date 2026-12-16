"""
FinTrack — Personal Budget & Expense Tracker
CMPSC 131 Final Project
"""

#Months list
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

#Categorizes what the ammount is
def categorize_amount(amount):
    #if amount is negative it is expense
    if amount < 0:
        return "Expense"

    #if amount is positive its income or refund
    elif amount > 0:
        return "Income or Refund"

    #otherwise no change
    else:
        return "No Change"

#checks if spent amount is over the limit
def is_over_budget(spent, limit):
    return spent > limit

#sorts the transactions
def sort_transactions(transactions):
    #inital sorted list
    sorted_transactions = []

    #gets every transaction in all transactions
    for transaction in transactions:
        #puts into list
        sorted_transactions.append(transaction)

    #goes through and sorts the transations by amount least to greatest
    for i in range(len(sorted_transactions)):
        for j in range(len(sorted_transactions) - 1):
            if sorted_transactions[j].amount > sorted_transactions[j + 1].amount:
                #temporary stores the transaction list
                temp = sorted_transactions[j]
                sorted_transactions[j] = sorted_transactions[j + 1]
                sorted_transactions[j + 1] = temp

    #outputs the sorted transaction list
    return sorted_transactions

#sorts the transactions by the date 
def sort_transactions_by_date(transactions):
    #inital sorted list
    sorted_transactions = []

    #gets every transaction in all transactions
    for transaction in transactions:
        #puts into list
        sorted_transactions.append(transaction)

    #two pointers
    for i in range(len(sorted_transactions)):
        for j in range(len(sorted_transactions) - 1):
            #gets the date of the two transactions that are being compared
            date1 = sorted_transactions[j].date
            date2 = sorted_transactions[j + 1].date

            #indexes string for year 
            year1 = date1[6:10]
            year2 = date2[6:10]

            #indexes for month
            month1 = date1[0:2]
            month2 = date2[0:2]

            #indexes for day
            day1 = date1[3:5]
            day2 = date2[3:5]

            #gets from oldest to newest 
            if (year1, month1, day1) > (year2, month2, day2):
                temp = sorted_transactions[j]
                sorted_transactions[j] = sorted_transactions[j + 1]
                sorted_transactions[j + 1] = temp

    #outputs the sorted transactions by date
    return sorted_transactions

#Identifies what a Transaction is
class Transaction:
    """Represents a single financial transaction."""

    def __init__(self, date: str, description: str, category: str, amount: float):
        self.date = date                # "MM/DD/YYYY"
        self.description = description
        self.category = category
        self.amount = amount

    #Translates the transaction into a string
    def to_line(self) -> str:
        return f"{self.date},{self.description},{self.category},{self.amount}"

    #How transactions will look when outputed
    def __str__(self) -> str:
        return f"{self.date} {self.description} {self.category} {round(self.amount, 2)}"

#The Core of the program
class BudgetTracker:
    """Holds all transactions and budget limits, and performs analysis."""

    #Shows what the tracker can do initially
    def __init__(self):
        self.transactions = []      # list of Transaction objects
        self.budget_limits = {}     # category (str) -> monthly limit (float)

    # ---------- Loading data ----------

    #Loads the file
    def load_from_file(self, filename: str) -> None:
        #opens file with read rights
        with open(filename, "r") as file:
            #strips the lines
            for line in file:
                line = line.strip()

                #if line is not empty
                if line != "":
                    #stripes the line to get transaction information
                    parts = line.split(",")
                    date = parts[0].strip()
                    description = parts[1].strip()
                    category = parts[2].strip()
                    amount = float(parts[3].strip())

                    #combines information into a transaction
                    transaction = Transaction(date, description, category, amount)
                    #adds transaction to tracker
                    self.transactions.append(transaction)

    #adding transactions to already inital transactions
    def add_transaction(self, date: str, description: str, category: str, amount: float) -> None:
        transaction = Transaction(date, description, category, amount)
        self.transactions.append(transaction)
        #shows transaction type
        print("Transaction type:", categorize_amount(amount))

    #outputs all transactions
    def view_transactions(self):
        for transaction in self.transactions:
            print(transaction)

    # ---------- Category summary (dictionaries) ----------

    #calculates the total spending  in each category
    def category_totals(self) -> dict:
        #totals dictionary
        totals = {} 

        #adds category to dictionary
        for transaction in self.transactions:
            category = transaction.category

            if category not in totals:
                totals[category] = 0.0

            #expenses
            if transaction.amount < 0:
                totals[category] += abs(transaction.amount)

            #income or refunds
            elif transaction.amount > 0:
                totals[category] -= transaction.amount

        #outputs the total dictionary
        return totals

    #gets the monthly totals
    #same as above but for monthly calculations
    def category_monthly_totals(self):
        monthly_totals = {}

        for transaction in self.transactions:
            category = transaction.category
            #gets the month
            month = int(transaction.date.split("/")[0]) - 1

            #monthly total
            if category not in monthly_totals:
                monthly_totals[category] = [0.0] * 12

            if transaction.amount < 0:
                monthly_totals[category][month] += abs(transaction.amount)
            elif transaction.amount > 0:
                monthly_totals[category][month] -= transaction.amount

        #outputs the monthly total
        return monthly_totals

    #sets the budget limit to limit from the user
    def set_budget_limit(self, category: str, limit: float) -> None:
        self.budget_limits[category] = limit

    #combines above functions and creates category summary
    def print_category_summary(self) -> None:
        #totals
        totals = self.category_totals()
        #monthly totals
        monthly_totals = self.category_monthly_totals()

        #gets each category totals
        for category in totals:
            print(f"{category}: ${round(totals[category], 2)}")

            #for each 12 months
            if category in self.budget_limits:
                for month in range(12):
                    #over budget month
                    if is_over_budget(monthly_totals[category][month], self.budget_limits[category]):
                        print("*** OVER BUDGET in", MONTHS[month], "***")

    # ---------- Monthly matrix (2D lists) ----------

    #builds a matrix which contains each month
    def build_monthly_matrix(self) -> tuple:
        #all the  categroies
        categories = []

        #for each transaction get the categroies for matrix
        for transaction in self.transactions:
            if transaction.category not in categories:
                categories.append(transaction.category)

        #sorts the categroeies from shortest to longest
        for i in range(len(categories)):
            for j in range(len(categories) - 1):
                if categories[j] > categories[j + 1]:
                    temp = categories[j]
                    categories[j] = categories[j + 1]
                    categories[j + 1] = temp

        #inital matrix list
        matrix = []

        #creates a row for each category
        for category in categories:
            matrix.append([0.0] * 12)

        #fills matrix with every transaction 
        for transaction in self.transactions:
            #gets the month
            month = int(transaction.date.split("/")[0])
            #rows
            row = categories.index(transaction.category)
            column = month - 1

            #adds the transaction amounts to new matricies position
            if transaction.amount < 0:
                matrix[row][column] += abs(transaction.amount)
            elif transaction.amount > 0:
                matrix[row][column] -= transaction.amount

        #outputs the categories and the matrix
        return categories, matrix

    #prints the monthly matrix
    def print_monthly_matrix(self) -> None:
        #gets the categories 
        categories, matrix = self.build_monthly_matrix()
        header = "Category"

        #formats the header so matrix looks clean
        while len(header) < 15:
            header = header + " "

        #adds the months into the header
        for month in MONTHS:
            while len(month) < 12:
                month = month + " "

            header = header + month

        #outputs the matrix header
        print(header)

        #for each category row in the matrix
        for i in range(len(categories)):
            #row is the categories name
            row = categories[i]

            #add spaces to fix formating
            while len(row) < 15:
                row = row + " "

            #for each 12 months
            for j in range(12):

                #adds dollar sign and formats the matrix inside
                amount = "$" + str(round(matrix[i][j], 2))

                #formating 
                while len(amount) < 12:
                    amount = amount + " "

                row = row + amount
            #outputs the formatted row 
            print(row)

    # ---------- Two-pointer refund matching ----------

    def find_refund_matches(self) -> list:
        #sort from least to greatest
        sorted_transactions = sort_transactions(self.transactions)

        #inital matches list
        matches = []

        #two pointers 
        left = 0
        right = len(sorted_transactions) - 1

        #keeps searching until the middle where both left and right meet
        while left < right:
            #adds the amounts
            total = sorted_transactions[left].amount + sorted_transactions[right].amount

            #if the transactions are less then 1 cent or cancel out
            if abs(total) <= 0.01:
                #adds to matches
                matches.append((sorted_transactions[left],sorted_transactions[right]))
                left += 1
                right -= 1

            #if the total is negative move left pointer up
            elif total < 0:
                left += 1

            #if the total is positive move the right pointer down 1
            else:
                right -= 1

        #output the matches
        return matches
    # ---------- Recursive binary search by date ----------

    #creates a binary search that goes the the transactions
    def recursive_binary_search(self, sorted_transactions, target_date, low, high):
        #no search found
        if low > high:
            return -1

        #middle transaction
        middle = (low + high) // 2

        #gets the middle transaction date
        middle_date = (sorted_transactions[middle].date[6:10] + sorted_transactions[middle].date[0:2] + sorted_transactions[middle].date[3:5])
        search_date = (target_date[6:10] + target_date[0:2] + target_date[3:5])

        #if the middle transaction date matches the search 
        if middle_date == search_date:
            #outputs the middle transaction
            return middle
        #if the middle transaction date is newer then the search date
        elif middle_date > search_date:
            #searches left part
            return self.recursive_binary_search(
                sorted_transactions, target_date, low, middle - 1
            )
        else:
            #searches the right part
            return self.recursive_binary_search(
                sorted_transactions, target_date, middle + 1, high
            )


    def find_transactions_by_date(self, target_date: str) -> list:
        #sorts the transactions by date
        sorted_transactions = sort_transactions_by_date(self.transactions)

        #recursive binary search sorted list for the date
        found_index = self.recursive_binary_search(
            sorted_transactions, target_date, 0, len(sorted_transactions) - 1
        )

        #inital matches list
        matches = []

        #checks if binary search found the date
        if found_index != -1:
            index = found_index

            #keep going backwards thru list to find specified date
            while index > 0 and sorted_transactions[index - 1].date == target_date:
                index -= 1

            #moves forward and tries to find the transactions matching the date
            while (index < len(sorted_transactions)
                and sorted_transactions[index].date == target_date):
                matches.append(sorted_transactions[index])
                index += 1

        #outputs the matches list
        return matches

    # ---------- Export / save / load ----------
    #exports the report to a file
    def export_report(self, filename: str) -> None:
        #builds the matrix
        categories, matrix = self.build_monthly_matrix()
        #gets the category totals
        totals = self.category_totals()
        #gets the monthly totals
        monthly_totals = self.category_monthly_totals()

        #write to the file that was given 
        with open(filename, "w") as file:
            #category header
            file.write("CATEGORY SUMMARY\n")

            #for each catergory in total
            for category in totals:
                #write to file the category and total
                file.write(f"{category}: ${round(totals[category], 2)}")

                #if the category is overbudget
                if category in self.budget_limits:
                    #go thru each month
                    for month in range(12):
                        #if month is over budget
                        if is_over_budget(monthly_totals[category][month], self.budget_limits[category]):
                            #Put overbudget warning 
                            file.write(" *** OVER BUDGET ***")
                            break
                #write new line to file for formatting
                file.write("\n")

            #Write monthly matrix padding 
            file.write("\nMONTHLY MATRIX\n")
            #write categoey formatting
            file.write("Category ")

            #for each month in the months list
            for month in MONTHS:
                #write month with space to file
                file.write(month + " ")

            #write a new file to the line for formatting and padding
            file.write("\n")

            #for the amount of categories
            for i in range(len(categories)):
                #write in file the category transaction plus formatting
                file.write(categories[i] + " ")

                #for each month (12)
                for j in range(12):
                    #write to the file the matrix 
                    file.write(str(round(matrix[i][j], 2)) + " ")

                #new line in file for formatting and padding
                file.write("\n")

    #saves the current sesion to a file that is given
    def save_session(self, filename: str) -> None:
        #open the file with write rights
        with open(filename, "w") as file:
            #for each transation
            for transaction in self.transactions:
                #write each transaction with new line
                file.write("TRANSACTION," + transaction.to_line() + "\n")

            #for each category in budget
            for category in self.budget_limits:
                #write to the file budge and the category and limit
                file.write(f"BUDGET,{category},{self.budget_limits[category]}\n")

    #load session from file 
    def load_session(self, filename: str) -> None:
        #transactions inital list
        self.transactions = []
        #budget limits dictionary
        self.budget_limits = {}

        #read file with read rights
        with open(filename, "r") as file:
            #for each line in the file
            for line in file:
                #strips the line
                line = line.strip()
                #splits the line into parts from the comma
                parts = line.split(",")

                #if it starts with Transaction
                if parts[0] == "TRANSACTION":
                    #read the transaction as an object in python
                    transaction = Transaction(
                        parts[1], parts[2], parts[3], float(parts[4])
                    )
                    #add all those transacttions into the global transactions
                    self.transactions.append(transaction)

                #if it starts with budget
                elif parts[0] == "BUDGET":
                    #read the budget limit part and set it to the 3rd part
                    self.budget_limits[parts[1]] = float(parts[2])

#checks if amount is a number
def get_valid_amount(prompt: str) -> float:
    #forever
    while True:
        #check if entered money is in float
        try:
            return float(input(prompt))
        #if it is not valid currency format then give error
        except ValueError:
            print("Please enter a valid number.")

#main function
def main() -> None:
    #variablize the tracker
    tracker = BudgetTracker()

    #keep showing this menu
    while True:
        print("\n===== FinTrack Menu =====")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for a transaction by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")

        #Asks for user input from menu
        choice = input("Choose an option: ").strip()

        #Loading transaction
        if choice == "1":
            filename = input("Enter filename: ").strip()
            tracker.load_from_file(filename)

        #viewing all transaction
        elif choice == "2":
            tracker.view_transactions()

        #adding a new transaction
        elif choice == "3":
            date = input("Enter date (MM/DD/YYYY): ").strip()
            description = input("Enter description: ").strip()
            category = input("Enter category: ").strip()
            amount = get_valid_amount("Enter amount: ")
            tracker.add_transaction(date, description, category, amount)

        #gets the category summary
        elif choice == "4":
            tracker.print_category_summary()

        #gets the monthly spending matrix
        elif choice == "5":
            tracker.print_monthly_matrix()

        #sets a budget limit
        elif choice == "6":
            category = input("Enter category: ").strip()
            limit = get_valid_amount("Enter monthly budget limit: ")
            tracker.set_budget_limit(category, limit)

        #finds a refund 
        elif choice == "7":
            matches = tracker.find_refund_matches()

            for purchase, refund in matches:
                print(purchase)
                print(refund)
                print()

        #search for the transaction by the date
        elif choice == "8":
            target_date = input("Enter date (MM/DD/YYYY): ").strip()
            matches = tracker.find_transactions_by_date(target_date)
            #no transactions found if there is no content 
            if len(matches) == 0:
                print("No transactions found")

            #if there is transaction in matches show the transaction
            else:
                for transaction in matches:
                    print(transaction)

        #Export the report as a file
        elif choice == "9":
            filename = input("Enter report filename: ").strip()
            tracker.export_report(filename)

        #save session to file
        elif choice == "10":
            filename = input("Enter save filename: ").strip()
            tracker.save_session(filename)

        #load session from file
        elif choice == "11":
            filename = input("Enter session filename: ").strip()
            tracker.load_session(filename)

        #exit the menu 
        elif choice == "12":
            print("Goodbye!")
            break

        #error message if invalid option chosen
        else:
            print("Invalid choice.")

#runs main
if __name__ == "__main__":
    main()