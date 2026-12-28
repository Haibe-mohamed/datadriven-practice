class BankAccount:
  def __init__(self, initial_balance):
    
    self.balance_amount = initial_balance
    self.history = []

  def deposit(self, amount):
    self.balance_amount += amount
    self.history.append(("deposit", amount))

  def withdraw(self, amount):
    if amount > self.balance_amount:
      raise ValueError

    self.balance_amount -= amount
    self.history.append(("withdraw", amount))

  def undo(self):
    if not self.history:
      return

    operation, amount = self.history.pop()

    if operation == "deposit":
      self.balance_amount -= amount
    elif operation == "withdraw":
      self.balance_amount += amount

  @property
  def balance(self):
    return self.balance_amount


def bank_account_simulator(initial_balance, ops):
  account = BankAccount(initial_balance)

  try:
    for op in ops:
      if op[0] == "deposit":
        account.deposit(op[1])

      elif op[0] == "withdraw":
        account.withdraw(op[1])

      elif op[0] == "undo":
        account.undo()

      elif op[0] == "balance":
        account.balance

    return account.balance

  except ValueError:
    return "ValueError"
  
  
initial_balance = 60
ops = [["undo"],["deposit",40],["withdraw",25],
  ["undo"],["undo"],["undo"],
  ["withdraw",60],["deposit",15]]
