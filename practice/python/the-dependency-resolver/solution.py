def launch_waves(tasks):
  if not tasks:
    return []

  position = {name: i for i, name in enumerate(tasks)}
  indegree = {}
  dependents = {name: [] for name in tasks}

  for name, prereqs in tasks.items():
    unique = set(prereqs)
    indegree[name] = len(unique)
    for p in unique:
      dependents[p].append(name)

  wave = [name for name in tasks if indegree[name] == 0]
  order = []

  while wave:
    order.extend(wave)          # flat list instead of appending the wave

    nxt = []
    for name in wave:
      for dep in dependents[name]:
        indegree[dep] -= 1
        if indegree[dep] == 0:
          nxt.append(dep)

    nxt.sort(key=position.get)
    wave = nxt

  if len(order) < len(tasks):
    raise ValueError("cycle detected: some tasks can never start")

  return order


tasks = {'load': ['transform'], 'notify': ['load'], 'extract': [], 'transform': ['extract']}
print(launch_waves(tasks))
# ['extract', 'transform', 'load', 'notify']
