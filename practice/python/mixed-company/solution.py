def filter_integer_numbers(items):
  return [item for item in items if isinstance(item, int) and not isinstance(item, bool)]

items = ["12",12,[1,2],30,{"id":5}]

print(filter_integer_numbers(items))
