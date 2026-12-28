#def filter_integer_numbers(items):
 # return [item for item in items if isinstance(item, int) and not isinstance(item, bool)]

#items = ["12",12,[1,2],30,{"id":5}]

#print(filter_integer_numbers(items))



##example 2

def filter_integer(items):
  return[item for item in items if isinstance(item, int) and not isinstance(item, bool)]



items = [4,True,0,9.75,False,"15",4]
print(filter_integer(items))
