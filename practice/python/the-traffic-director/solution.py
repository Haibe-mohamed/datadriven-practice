#def load_balancer_round_robin(servers: list, requests: list) -> dict:
  

#  return {
 #   request: servers[i % len(servers)]
 #   for i, request in enumerate(requests)
  #}




##
def load_balance_round_robin(servers: list, requests: list) -> dict:
  
  return{
    request: servers[i % len(servers)]
    for i, request in enumerate(requests)
  }
servers = ["api-east","api-west"]

request = ["req-412","req-405","req-431","req-412","req-420"]

print(load_balance_round_robin(servers, request))
