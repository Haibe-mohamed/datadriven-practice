
def the_repeat_offenders(items: list):
  seen = set()
  duplicates = []

  for item in items:
    if item in seen:
      if item not in duplicates:
        duplicates.append(item)
    else:
      seen.add(item)

  return sorted(duplicates, key=items.index)


#items = [1, 2, 3, 2, 1, 4]

#print(the_repeat_offenders(items))

  


#example 2

def find_repeat_offenders(items: list):
  seen = set()
  duplicates = []
  
  
  for item in items:
    if item in seen:
      if item not in duplicates:
        duplicates.append(item)
    else: 
      seen.add(item)
  return sorted(duplicates, key = items.index)
items = [5,5,8,9,7,8,9,3,2,1,3,2]

print(find_repeat_offenders(items))








  
