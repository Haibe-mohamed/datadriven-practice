def group_trips_by_destination(trips):
  totals = {}
  
  for trip in trips:
    destination = trip["destination"]
    days = trip["duration_days"]
    
    if destination not in totals:
      totals [destination] = 0
      
    totals [destination] += days
  


  return totals

trips = [{"destination":"Rome","duration_days":6},
  {"destination":"Oslo","duration_days":0},
  {"destination":"Rome","duration_days":2},
  {"destination":"Nairobi","duration_days":10}
]
print(group_trips_by_destination(trips))
