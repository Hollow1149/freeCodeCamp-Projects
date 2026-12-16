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


food = Category("food")
goon = Category("goon")
food.deposit(800, "SOmething more")
food.deposit(8999.023, "drugs")
_ = food.withdraw(302, "meds")
_ = food.withdraw(123, "goed")
_ = food.transfer(1000, goon)
print(food)


def create_spend_chart(categories):
    pass
