#def nth_highest_key(n: int, data: dict[str, int]) -> str| None:
  
#  if n < 1 or n > len(data):
#    return None

#  sorted_players = sorted(
#    data.items(),
#    key=lambda x: (-x[1], x[0])
#  )

#  return sorted_players[n - 1][0]


# Example
#n = 2
#data =  {"a":1,"b":2,"c":100,"d":30}

#print(nth_highest_key(n, data))
 



#example 2

def nth_highest_key(n: int, data: dict[str, int]) -> str| None:
  if n < 1 or n > len(data):
    return None
  
  
  sorted_players = sorted(
    data.items(),
    key=lambda x: (-x[1], x[0])
  )
  
  return sorted_players[n - 1][0]

n = 3
data =  {"a":3,"b":6,"c":10,"d":40}

print(nth_highest_key(n, data))
