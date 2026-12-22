
def rank_asset_classes(holdings):
  totals = {}

  # Step 1: Add together values for each asset class
  for holding in holdings:
    asset = holding["asset_class"]
    value = holding["market_value"]

    totals[asset] = totals.get(asset, 0) + value

  # Step 2: Sort by value (highest first), then alphabetically
  sorted_assets = sorted(
    totals.items(),
    key=lambda item: (-item[1], item[0])
  )

  # Step 3: Assign positions starting from 1
  rankings = {}

  for position, (asset, value) in enumerate(sorted_assets, start=1):
    rankings[asset] = position

  return rankings
