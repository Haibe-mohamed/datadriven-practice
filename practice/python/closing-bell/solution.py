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
