#def missing_keys(record: dict, required: list) -> list:
  #missing = set(required) - set(record.keys())
 # return sorted(missing)


#record = {"age":30,"name":"Alice","email":"a@b.com"}
#required = ["name","age","email","id"]
#print(missing_keys(record, required))


##example 2

def missing_keys(record: dict, required: list) -> list:
  missing = set (required) - set(record.keys())
  return sorted(missing)

record = {"a":1,"b":2}
required = ["a","b"]

print(missing_keys(record, required))
