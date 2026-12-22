def shortest_unique_tags(metrics: list) -> list:
  if not metrics:
    return []

  result = []
  for idx, name in enumerate(metrics):
    others = metrics[:idx] + metrics[idx + 1:]
    tag = ""

    for length in range(1, len(name) + 1):
      candidates = {name[i:i + length] for i in range(len(name) - length + 1)}
      valid = [c for c in candidates
           if not any(c in other for other in others)]
      if valid:
        tag = min(valid)
        break

    result.append(tag)

  return result
