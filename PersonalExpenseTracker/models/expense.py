from datetime import date


class Expense:
    def __init__(self, title, amount, category):
        self.title = title
        self.amount = amount
        self.category = category
        self.today=date.today()

    def display(self):
        print(f"Title: {self.title}")
        print(f"Amount: {self.amount}")
        print(f"Category: {self.category}")
        print(f"Date : {self.today}")

    def __str__(self):
        return (
            f"Title: {self.title} -- "
            f"Amount: {self.amount} -- "
            f"Category: {self.category} -- "
            f"Date: {self.today}"
        )