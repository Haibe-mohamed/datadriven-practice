def group_trips_by_destination(trips):
  totals = {}
  
  for trip in trips:
    destination = trip["destination"]
    days = trip["duration_days"]
    
    if destination not in totals:
      totals [destination] = 0
      
    totals [destination] += days
  


  return totals

trips = [{"destination":"Lisbon","duration_days":4},
  {"destination":"Tokyo","duration_days":9},
  {"destination":"Lisbon","duration_days":3}]
print(group_trips_by_destination(trips))
