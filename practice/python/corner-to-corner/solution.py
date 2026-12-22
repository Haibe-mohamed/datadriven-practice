def extract_diagonal(cells: list, size: int) -> list:
  diagonal = []

  for i in range(size):
    index = i * size + i
    diagonal.append(cells[index])

  return diagonal

cells = [10, 20, 30, 40]
size = 2

print(extract_diagonal(cells, size))
