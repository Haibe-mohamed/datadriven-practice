#def chunk_list(records, n):
  
 
#  return [records[i:i+n] for i in range(0, len(records), n)]
  
 
 ##
def batch_records(records, n):
  batches = []

  for i in range(0, len(records), n):
    batch = records[i:i+n]
    batches.append(batch)

  return batches

records = [1,4,3,6,8,9,11,14]
n = 3
print(batch_records(records, n))
  
