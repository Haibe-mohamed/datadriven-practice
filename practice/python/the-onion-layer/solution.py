#def generate_spiral_order(matrix: list) -> list:






  #return



def the_onion_layer(matrix: list) -> list:
  # Why: Defines the function. It takes a 2D list (list of rows) and returns a flat list of the elements in spiral order.
  if not matrix or not matrix[0]:
    return[]
  #Why: Guards against empty input. not matrix catches [] (no rows). not matrix[0] catches [[]] (a row exists but has no columns).
  # Without this, matrix[0] on line 9 would raise an IndexError for []. The or short-circuits, 
  #so matrix[0] is only evaluated when matrix is non-empty.
  
  result = []
  top, bottom = 0, len(matrix) - 1
  left, right = 0, len(matrix[0]) - 1
  
  
  while top <= bottom and left <= right:
    for col in range(left, right + 1):
      result.append(matrix[top][col])
    top += 1
    
  

    for row in range(top, bottom + 1):          # ↓
      result.append(matrix[row][right])
    right -= 1

    if top <= bottom:
      for col in range(right, left - 1, -1): # ←
        result.append(matrix[bottom][col])
      bottom -= 1

    if left <= right:
      for row in range(bottom, top - 1, -1): # ↑
        result.append(matrix[row][left])
      left += 1

  return result

  matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
  print(the_onion_layer(matrix))
