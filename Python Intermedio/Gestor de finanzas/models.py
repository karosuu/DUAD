class Category:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def __str__(self):
        return f"Categoria: {self.name} | Color: {self.color}"

class Transaction:
    def __init__(self, title, amount, category, transaction_type, date):
        self.title = title
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date

# category1 = Category("Food", "#FFA500")
# transaction1 = Transaction("pizza", 25, category1, "Expense","12/12/2026")

# Name: Food
# Color: "#FFA500"
    
# print(transaction1.title)
# print(transaction1.amount)
# print(transaction1.category.name)
# print(transaction1.transaction_type)
# print(transaction1.date)
