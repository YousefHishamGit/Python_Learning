
from models.expense import Expense
from services.expense_tracker import ExpenseTracker


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n========== Expense Tracker ==========")
        print("1. Add Expense")
        print("2. Show Expenses")
        print("3. Show Total Expenses")
        print("4. Search By Category")
        print("5. Get Most Expensive")
        print("6. Get Average Expense")
        print("7. Delete Expense")
        print("0. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            title = input("Enter title: ")
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")

            expense = Expense(title, amount, category)
            tracker.add_expense(expense)

            print("Expense added successfully!")

        elif choice == "2":
            tracker.show_expenses()

        elif choice == "3":
            print(f"Total: {tracker.get_total()}")

        elif choice == "4":
            category = input("Enter category: ")
            results = tracker.get_expenses_by_category(category)

            for expense in results:
                print(expense)

        elif choice == "5":
            result = tracker.get_max()

            if result:
                print(f"Most expensive: {result}")
            else:
                print("No expenses recorded.")
        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


main()
