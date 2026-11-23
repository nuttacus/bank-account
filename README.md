# Bank Account Class

A small Python class that models a bank account, written to practise object-oriented design.

## What the `Account` class does

- `Account(initial_balance)` creates an account and rejects a negative starting balance.
- `deposit(amount)` adds money and rejects zero or negative amounts.
- `withdraw(amount)` removes money and rejects invalid amounts or amounts above the balance.
- `balance` is a read-only property, so the balance can only change through deposits and withdrawals.
- `Account.accounts_created` is a class variable that counts every account made.
- `__repr__` gives a readable description for debugging.

Invalid operations raise `ValueError` with a clear message.

## Run the demo

```
python account.py
```

The demo creates two accounts, makes a deposit and a withdrawal, and prints the balances and the account count.

## What I learned

Encapsulation with a private attribute and a property, class variables versus instance variables, validation with exceptions, and type hints.

## Next steps

- Add a `tests/` folder with `pytest` tests for deposits, withdrawals and error cases.

Built by Chloe.
