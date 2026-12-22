  
def sum_column(lines, column_name: str) -> float:
  it = iter(lines)
  header = next(it, None)
  if header is None:
    return 0.0

  cols = header.strip().split(",")
  if column_name not in cols:
    return 0.0
  idx = cols.index(column_name)

  total = 0.0
  for line in it:
    parts = line.strip().split(",")
    try:
      total += float(parts[idx])
    except (IndexError, ValueError):
      continue
  return total
  

lines = ["amount,note","1.5,ok","xx,bad","2.25,ok"]
column_name = "amount"

print(sum_column(lines, column_name))
