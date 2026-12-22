#def activity_time_ledger(activities: list[dict], targets: list[str]) -> int:
  #target_set = set(targets)
  #total = 0

 # for activity in activities:
 #   if activity["name"] in target_set:
#      total += activity["minutes"]

  #return total  


### example

def activity_times_ledger(activities: list[dict], targets: list[str]) -> int:
  target_set = set(targets)
  total = 0
  
  
  
  for activity in activities:
    if activity ["name"] in target_set:
      total += activity["minutes"]
    
  return total 

activities = [{"name":"swim","minutes":40}]

targets = ["run"]

print(activity_times_ledger(activities, targets))
