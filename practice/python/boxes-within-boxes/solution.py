#def lazy_flatten(data: list) -> list:
  
  
 # result = []                       # Step 1
 # for slot in data:                 # Step 2
   # if isinstance(slot, list):    # Step 3
   #   result.extend(slot)       # Step 4
   # else:
  #    result.append(slot)       # Step 5
 # return result     

def lazy_stream(data: list) -> list:
  
  result = []

  
  for slot in data:
    if isinstance(slot, list):
      result.extend(slot)
    else: 
      result.append(slot)
  return result


data = ["hello",["world"]]
print(lazy_stream(data))
