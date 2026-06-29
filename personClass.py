class PersonClass:  
    def __init__(self, firstName, lastName):
        self.firstName = firstName
        self.lastName = lastName
        self.income = {}
        self.expense = {}
    
    def total_income(self):
        return sum(self.income.values())
    
    def total_expense(self):
        return sum(self.expense.values())
    
    def account_info(self):
        return {
            "Name": f"{self.firstName} {self.lastName}",
            "Incomes": self.income,
            "Expenses": self.expense,
            "Total Income": self.total_income(),
            "Total Expenses": self.total_expense()
        }
    
    def add_income(self, description, amount):
        self.income[description] = amount
    
    def add_expense(self, description, amount):
        self.expense[description] = amount
    
    def account_balance(self):
        return self.total_income() - self.total_expense()
    
