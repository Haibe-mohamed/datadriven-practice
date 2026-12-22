def reconcile(source_a: list[dict], source_b: list[dict], id_field: str) -> dict:
  a_dict = {record[id_field]: record for record in source_a}
  b_dict = {record[id_field]: record for record in source_b}

  ids_a = set(a_dict)
  ids_b = set(b_dict)

  only_a = sorted(ids_a - ids_b)
  only_b = sorted(ids_b - ids_a)

  matches = []
  mismatches = []

  for record_id in sorted(ids_a & ids_b):
    a = a_dict[record_id]
    b = b_dict[record_id]

    fields = (set(a) | set(b)) - {id_field}
    differences = {}

    for field in sorted(fields):
      value_a = a.get(field)
      value_b = b.get(field)

      if value_a != value_b:
        differences[field] = {
          "a": value_a,
          "b": value_b
        }

    if differences:
      mismatches.append({
        "id": record_id,
        "differences": differences
      })
    else:
      matches.append(record_id)

  return {
    "only_a": only_a,
    "only_b": only_b,
    "matches": matches,
    "mismatches": mismatches
  }
