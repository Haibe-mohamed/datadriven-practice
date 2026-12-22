def the_never_ending_sequence(n: int):
  sequence = []
  a, b = 0, 1

  for _ in range(n):
    sequence.append(a)
    a, b = b, a + b

  return sequence

#n = 1

#print(the_never_ending_sequence(n))  

##example 2

def the_never_ending_sequences(n: int):
  sequence = []
  a, b = 0, 1
  
  for _ in range(n):
    sequence.append(a)
    a, b = b, a + b
  
  return sequence

n = 6
  
print(the_never_ending_sequences(n))
