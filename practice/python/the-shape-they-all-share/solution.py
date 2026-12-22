def merge_tables(tables):
  if not tables:
    return []

  common = None
  for table in tables:
    for row in table:
      common = set(row) if common is None else common & row.keys()

  if common is None:
    return []

  return [
    {k: v for k, v in row.items() if k in common}
    for table in tables
    for row in table
  ]
