def common_glob_prefix(patterns: list) -> str:
  if not patterns:
    return ""

  result = []
  for i in range(min(len(p) for p in patterns)):
    concrete = {p[i] for p in patterns if p[i] != "?"}
    if len(concrete) > 1:
      break
    result.append(concrete.pop() if concrete else "?")

  return "".join(result)
