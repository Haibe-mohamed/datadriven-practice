def dict_diff_keys(d1: dict, d2: dict) -> dict:
  added = {}
  removed = {}
  changed = {}

  for key in d2:
    if key not in d1:
      added[key] = d2[key]

  for key in d1:
    if key not in d2:
      removed[key] = d1[key]

    elif d1[key] != d2[key]:
      old_value = d1[key]
      new_value = d2[key]
      changed[key] = [old_value, new_value, new_value - old_value]

  return {
    "added": added,
    "removed": removed,
    "changed": changed
  }
