#def rotate_anticlockwise(matrix):
#  n = len(matrix)
#  return [[matrix[j][n - 1 - i] for j in range(n)] for i in range(n)]



def rotate_anticlockwise(matrix):
  n = len(matrix)
  return [[matrix[j][n - 1 - i] for j in range(n)] for i in range(n)]
matrix = [[8,2], [7,5]]
print(rotate_anticlockwise(matrix))
  






 
