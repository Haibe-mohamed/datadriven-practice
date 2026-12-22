from collections import deque


def run_tasks(tasks):
  if not tasks:
    return {}

  ops = {
    "add": lambda x, y: x + y,
    "sub": lambda x, y: x - y,
    "mul": lambda x, y: x * y,
    "div": lambda x, y: x / y,
  }

  indegree = {}
  dependents = {name: [] for name in tasks}

  for name, spec in tasks.items():
    deps = spec["deps"]
    indegree[name] = len(deps)
    for d in deps:
      if d not in tasks:
        raise ValueError(f"unknown dependency: {d}")
      dependents[d].append(name)

  queue = deque(name for name, deg in indegree.items() if deg == 0)
  outputs = {}

  while queue:
    name = queue.popleft()
    spec = tasks[name]

    combined = sum(outputs[d] for d in spec["deps"])

    op_name, arg = spec["op"].split()
    outputs[name] = ops[op_name](combined, float(arg))

    for nxt in dependents[name]:
      indegree[nxt] -= 1
      if indegree[nxt] == 0:
        queue.append(nxt)

  if len(outputs) < len(tasks):
    raise ValueError("cycle detected in task dependencies")

  return outputs  
