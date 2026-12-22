
#def average_metrics(data):
  #totals = {}
  #counts = {}

  #for name, value in data:
  #  totals[name] = totals.get(name, 0) + value
  #  counts[name] = counts.get(name, 0) + 1

  #return {
  #  name: totals[name] / counts[name]
  #  for name in totals
  #}



#######

def average_metrics(data):
  totals = {}
  counts = {}

  for name, value in data:
    totals[name] = totals.get(name, 0) + value
    counts[name] = counts.get(name, 0) + 1

  return {
    name: totals[name] / counts[name]
    for name in totals
  }


data = [["x", 100]]

print(average_metrics(data))
