def group_trips_by_destination(trips):
  totals = {}
  
  for trip in trips:
    destination = trip["destination"]
    days = trip["duration_days"]
    
    if destination not in totals:
      totals [destination] = 0
      
    totals [destination] += days
  


  return totals
