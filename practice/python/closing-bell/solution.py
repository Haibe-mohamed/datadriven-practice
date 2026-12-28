def portfolio_profit_calculator(prices: dict[str, float], purchases: list[list]):
  latest_price = prices[max(prices)]
  total_profit = 0

  for date, quantity in purchases:
    total_profit += quantity * (latest_price - prices[date])

  return total_profit


def portfolio_profit_calculator(prices: dict[str, float], purchases: list[list]):
  latest_price = prices[max(prices)]
  total_profit = 0 
  
  for date, quantity in purchases: 
    total_profit+= quantity * (latest_price - prices[date])
    
  return total_profit 
  
  


########

user_id = 8814
event = "checkout"
subtotal_cents = 14997
print("user", user_id, event)
print("user", user_id, event, sep="|")
print("subtotal:", end=" ")
print(subtotal_cents)
print(f"user {user_id} spent ${subtotal_cents / 100:.2f} on {event}")
print(f"{subtotal_cents * 3:,} cents across 3 orders")
