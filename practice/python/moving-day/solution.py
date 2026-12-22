def migrate_records(records: list[dict], operations: list[dict]) -> list[dict]:
  def get_parent(record, path, create=False):
    keys = path.split(".")
    current = record

    for key in keys[:-1]:
      if key not in current:
        if not create:
          return None, None
        current[key] = {}

      if not isinstance(current[key], dict):
        return None, None

      current = current[key]

    return current, keys[-1]

  for record in records:
    for operation in operations:
      op = operation["op"]
      path = operation["path"]

      if op == "add":
        parent, key = get_parent(record, path, create=True)

        if parent is not None and key not in parent:
          parent[key] = operation["default"]

      elif op == "rename":
        parent, key = get_parent(record, path)

        if parent is not None and key in parent:
          parent[operation["new_name"]] = parent.pop(key)

      elif op == "remove":
        parent, key = get_parent(record, path)

        if parent is not None:
          parent.pop(key, None)

      elif op == "cast":
        parent, key = get_parent(record, path)

        if parent is not None and key in parent:
          value = parent[key]
          target_type = operation["target_type"]

          try:
            if target_type == "int":
              parent[key] = int(float(value))
            elif target_type == "float":
              parent[key] = float(value)
            elif target_type == "str":
              parent[key] = str(value)
          except (ValueError, TypeError, OverflowError):
            pass

  return records  
