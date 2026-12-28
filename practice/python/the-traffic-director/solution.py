def load_balancer_round_robin(servers: list, requests: list) -> dict:
  

  return {
    request: servers[i % len(servers)]
    for i, request in enumerate(requests)
  }
