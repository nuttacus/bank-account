class Account:
    """Model a bank account with deposits, withdrawals, and a balance."""

    accounts_created: int = 0

    def __init__(self, initial_balance: float = 0.0) -> None:
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self._balance: float = initial_balance
        Account.accounts_created += 1

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self._balance += amount
        else:
            raise ValueError("Deposit amount must be positive")

    def withdraw(self, amount: float) -> None:
        if 0 < amount <= self._balance:
            self._balance -= amount
        else:
            raise ValueError("Insufficient funds or invalid withdrawal amount")

    @property
    def balance(self) -> float:
        return self._balance

    def __repr__(self) -> str:
        return f"Account(balance={self._balance})"


if __name__ == "__main__":
    account1 = Account(100)
    account2 = Account(200)

    print(f"Account 1 Balance: R{account1.balance}")
    print(f"Account 2 Balance: R{account2.balance}")

    account1.deposit(50)
    account2.withdraw(30)
    print("Deposited R50 into account 1")
    print("Withdrew R30 from account 2")

    print("After transactions:")

    print(f"Account 1 Balance: R{account1.balance}")
    print(f"Account 2 Balance: R{account2.balance}")
    print(f"Total Accounts Created: {Account.accounts_created}")
