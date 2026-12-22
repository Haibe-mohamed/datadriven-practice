def left_join(left, right, key="key"):
  # Every right-side column, in first-seen order, excluding the join key
  columns = []
  seen = set()
  for rec in right:
    for field in rec:
      if field != key and field not in seen:
        seen.add(field)
        columns.append(field)

  # Index only the FIRST right record for each key
  first_match = {}
  for rec in right:
    if key in rec and rec[key] not in first_match:
      first_match[rec[key]] = rec

  result = []
  for row in left:
    match = first_match.get(row.get(key), {}) if key in row else {}
    merged = dict(row)                      # keep the left record intact
    for col in columns:
      merged[col] = match.get(col)        # None if unmatched or field missing
    result.append(merged)
  return result  




####
