def caesar_shift_check(a: str, b: str):
  if len(a) != len(b):
    return False
  
  if len(a) == 0:
    return True
  
  k = (ord(b[0]) - ord(a[0])) % 26
  #this line code calculates the shift using the first character
  for i in range(len(a)):
    shift = (ord(b[i]) - ord(a[i])) % 26
    
    if shift != k:
      return False
  # All character have the same shift
  return True

#given inputs
a = "xyz"
b = "zab"

print(caesar_shift_check(a,b))

  
  
  
  
