
class ExpenseTracker:

    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def show_expenses(self):
        if not self.expenses:
            print("No expenses recorded.")
            return
        for i,exp in enumerate(self.expenses,start=1):
            print(f"{i}.. {exp}")

    def get_total(self)-> float:
        return sum(exp.amount for exp in self.expenses)
    def get_max(self)-> float:
        return max(self.expenses, key=lambda exp: exp.amount)

    def get_expenses_by_category(self,category):
        if not self.expenses:
            print("No expenses recorded.")
            return
        for exp in self.expenses:
            if exp.category == category:
                print(f"## {exp}")

