from bank import BankAccount

def test_deposit_increases_balance():
    account = BankAccount(balance=100)
    new_balance = account.deposit(50)
    assert new_balance == 150
def test_withdraw_decreases_balance():
    account = BankAccount(balance=1000)
    new_balance= account.withdraw(200)
    assert new_balance == 800