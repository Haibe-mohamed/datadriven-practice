





def filter_integers(items):
  return [item for item in items if isinstance(item, int) and not isinstance(item, bool)]
