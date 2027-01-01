def tokenize(line: str) -> list:
  return line.split()

line = " user_id\tevent_type created_at "
print(tokenize(line))
