def reshape(records: list) -> dict:
  result = {}

  for record in records:
    row = record["row"]
    col = record["col"]
    val = record["val"]

    if row not in result:
      result[row] = {}

    result[row][col] = val

  return result

records = [{"col":"c1","row":"r1","val":1}]

print(reshape(records))













  
