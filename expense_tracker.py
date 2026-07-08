import csv
class ExpenseTracker :

    def __init__(self):
        self.expenses = [] 
    def add_expense(self, category, amount, date):
        self.expenses.append({
            'category': category,
            'amount': amount,
            'date': date
        })

    def save_to_csv(self):
        fieldnames = ['category', 'amount', 'date']
        rows = self.expenses
        with open("people_dict.csv", mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)   

    def load_from_csv(self):
        with open("people_dict.csv", mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.expenses.append(row)
            
tracker = ExpenseTracker()
tracker.add_expense('food', '12', '7/7/2026')
tracker.add_expense('gas', '20', '7/8/2026')
tracker.save_to_csv()

tracker2 = ExpenseTracker()
tracker2.load_from_csv()
print(tracker2.expenses)

