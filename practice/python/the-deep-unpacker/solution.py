#def flatten_nested(lst: list) -> list:
#  result = []

  #for item in lst:
  #  if isinstance(item, list):
  #    result.extend(flatten_nested(item))
  #  else:
  #    result.append(item)

  #return result




def flatten_nested(lst: list) -> list:
  result = []

  for item in lst:
    if isinstance(item, list):
      result.extend(flatten_nested(item))
    else:
      result.append(item)

  return result

lst = [[1,2,3]]
print(flatten_nested(lst))
