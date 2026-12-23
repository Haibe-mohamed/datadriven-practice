
def count_log_levels(log_lines: list[str]) -> list:

  counts = {}

  for line in log_lines:

    # Check whether the line has valid brackets
    if not line.startswith("[") or "]" not in line:
      level = "UNKNOWN"
    else:
      level = line[1:line.index("]")].strip()

      if not level:
        level = "UNKNOWN"

    # Count each log level
    counts[level] = counts.get(level, 0) + 1

  # Handle an empty list
  if not counts:
    return [{}, ""]

  # Find the most frequent level
  most_frequent = max(counts, key=counts.get)

  return [counts, most_frequent]
