def extract_odd_numbers(s):
  numbers = s.split()
  result =[]
  
  
  for num in numbers:
    num = int(num)
    
    if num % 2!= 0:
      result.append(num)

  return result


##example 2

def extract_odd_numbes(s):
  numbers = s.split()
  result = []
  
  
  for num in numbers:
    num = int(num)
    
    if num % 2!= 0:
      result.append(num)
  return result


s = "10 15 22 33"
print(extract_odd_numbes(s))






  
