#def max_capacity(heights: list) -> int:
 
  #max_capacity = 0

  #for i in range(len(heights)):
   # for j in range(i + 1, len(heights)):
   #   capacity = min(heights[i], heights[j]) * (j - i)

  #    max_capacity = max(max_capacity, capacity)

 # return max_capacity
#heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]

#print(max_capacity(heights))



####


def max_capacity( heights: list) -> int: 
  max_capacity = 0 
  for i in range(len(heights)):
    for j in range (i + 1, len(heights)):
      capacity = min(heights[i], heights[j]) * (j - i)
    
      max_capacity = max(max_capacity, capacity)
  return max_capacity 
#heights = [3, 6, 2, 5]
#print(max_capacity(heights))





def max_capacity(heights: list) -> int:
  max_capacity = 0 
  for i in range(len(heights)):
    for j in range (i + 1, len(heights)):
      capacity = min(heights[i], heights[j]) * (j - i)
      
      
      
      max_capacity = max(max_capacity, capacity)
  return max_capacity
heights =  [3, 10, 5, 9]
print(max_capacity(heights))
