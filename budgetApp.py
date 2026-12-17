from math import ceil, floor
from typing import TypedDict, override


class transaction(TypedDict):
    amount: float
    description: str


class Category:
    def __init__(self, name: str) -> None:
        self.name: str = name
        self.ledger: list[transaction] = []

    def deposit(self, amount: float, description: str = ""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount: float, description: str = ""):

        if not self.check_funds(amount):
            return False

        withdraw_transaction: transaction = {
            "amount": amount * -1,
            "description": description,
        }
        prev_length: float = len(self.ledger)
        self.ledger.append(withdraw_transaction)
        return bool(
            prev_length + 1 == len(self.ledger) and withdraw_transaction in self.ledger
        )

    def get_balance(self) -> float:
        total_balance: float = 0
        for i in self.ledger:
            total_balance += i["amount"]

        return total_balance

    def transfer(self, amount: float, other: "Category"):

        if not self.check_funds(amount):
            return False

        transfer_credit: transaction = {
            "amount": amount * -1,
            "description": f"Transfer to {other.name}",
        }
        transfer_debit: transaction = {
            "amount": amount,
            "description": f"Transfer from {self.name}",
        }
        prev_length_self: float = len(self.ledger)
        prev_length_other: float = len(other.ledger)
        self.ledger.append(transfer_credit)
        other.ledger.append(transfer_debit)

        return bool(
            prev_length_self + 1 == len(self.ledger)
            and prev_length_other + 1 == len(other.ledger)
            and transfer_credit in self.ledger
            and transfer_debit in other.ledger
        )

    def check_funds(self, amount: float):
        return not amount > self.get_balance()

    @override
    def __str__(self) -> str:
        transaction_history: str = ""

        header_stars: int = 30 - len(self.name)

        if len(self.name) >= 30:
            transaction_history += self.name[:30]
        else:
            transaction_history += (
                ("*" * floor(header_stars / 2))
                + self.name
                + ("*" * ceil(header_stars / 2))
                + "\n"
            )

        for i in self.ledger:
            num_string: str = str(f"{i['amount']:.2f}")
            description_string: str = f"{i['description']:.23}"
            transaction_history += (
                description_string
                + (" " * (30 - (len(description_string) + len(num_string))))
                + num_string
                + "\n"
            )

        transaction_history += f"Total: {self.get_balance():.2f}"
        return transaction_history


def create_spend_chart(categories: list["Category"]):
    total_expenditure: float = 0
    category_expenses: list[float] = []
    category_names: list[str] = [i.name for i in categories]
    longest_name_length: int = max(len(i) for i in category_names)
    chart: str = ""

    for objs in categories:
        current_expense: float = 0
        for expense in objs.ledger:
            if expense["amount"] < 0:
                current_expense += expense["amount"] * -1
        category_expenses.append(current_expense)

    total_expenditure = sum(category_expenses)
    category_expense_percentage: list[int] = [
        (floor(i / total_expenditure * 100)) for i in category_expenses
    ]

    chart += "Percentage spent by category"

    for i in range(100, -1, -10):
        if i == 0:
            chart += f"\n  {i}| "
        elif i == 100:
            chart += "\n100| "
        else:
            chart += f"\n {i}| "

        for j in category_expense_percentage:
            if j >= i:
                chart += "o  "
            else:
                chart += "   "

    chart += "\n    -" + "---" * len(category_expense_percentage)
    for i in range(longest_name_length):
        chart += "\n"
        chart += " " * 5
        for j in category_names:
            if len(j) > i:
                chart += f"{j[i]}  "
            else:
                chart += " " * 3

    return chart


food = Category("Food")
meds = Category("Clothing")
guns = Category("Auto")
food.deposit(800, "Pocket Money")
food.deposit(8999.023, "More Pocket Money")
guns.deposit(1000, "Laser Funds")
_ = guns.withdraw(123, "pellets")
_ = guns.withdraw(223, "More pellets")
_ = food.withdraw(302, "bread")
_ = food.withdraw(123, "butter")
_ = food.transfer(1000, meds)
_ = meds.transfer(100, food)
print(food)
print(create_spend_chart([food, guns, meds]))
