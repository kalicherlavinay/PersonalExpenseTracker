class Expense:

    def __init__(self, expense_id, title, amount, category, date):
        self.id = expense_id
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date

    def __str__(self):
        return (
            f"{self.id}\t"
            f"{self.title}\t"
            f"{self.amount}\t"
            f"{self.category}\t"
            f"{self.date}"
        )