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
    total_profit += quantity * (latest_price - prices[date])
    
  return total_profit 
  
  


######## example2
def porfolio_profits_calculator(prices: dict[str, float], purchases: list[list]):
  latest_prices = prices[ma(prices)]
  total_profit = 0
  
  for date, quantity in purchases:
    total_profit += quantity * (latest_price - prices[date])
  return total_prices

prices = {"2024-03-28":52.5,"2024-04-01":58.25,"2024-04-02":61.5,"2024-04-03":55.75}

purchases = [["2024-04-02",6],["2024-03-28",5],["2024-04-02",3],["2024-04-03",8]]


print(porfolio_profits_calculator)
