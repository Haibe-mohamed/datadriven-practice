#def new_faces(daily_visitors):
  #seen = set()
 # result = []
  
  #for day in daily_visitors:
   # count = 0
    #for name in day:
     # if name not in seen:
    #    count += 1
   #     seen.add(name)
  #  result.append(count)
  
 # return result
#daily_visitors =[
  #["ann","bo","ann"],
  #["bo","cy"],
  #["cy","dee","ann"]
 # ]


#result = new_faces(daily_visitors)
#print(result)


  #return


#def count_new_visitors(daily_visitors):
#  seen = set()
 # results = []
#for day in daily_visitors:
 # count = 0
 #for name in day:
 # if name not in seen:
  #  count += 1
  # seen.add(name)
 #results.append(count)
 #return results
#daily_visitors = [
 # ["Ali", "John", "Ali"],
  #["Sarah", "John", "David"],
  #["Ali", "Mary", "Sarah"],
  #["Peter", "David"]
#]#

#result = count_new_visitors(daily_visitors)
#print(result)


def new_faces(daily_visitors):
  seen = set()
  result =  []
  
  for day in daily_visitors:
    count = 0
    for name in day:
      if name not in seen:
        count += 1
        seen.add(name)
    result.append(count)
  return result
 
daily_visitors = []
    
result = new_faces(daily_visitors)
print(result)
