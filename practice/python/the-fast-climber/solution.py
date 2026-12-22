#def power_fast(base: float, exp: int) -> float:
  #if exp == 0:
   # return 1 
  
  
  #if exp < 0:
    #base = 1 / base
   # exp = - exp
  #result = 1
  
  #while exp > 0:
   # if exp % 2 == 1:
  #    result *= base
 #   base *= base
#    exp //= 2
  
  
 # return result


#print(power_fast (2,10))


###example 2 

def power_faster(base: float, exp: int) -> float:
  if exp == 0:
    return 1
  
  if exp < 0:
    if base == 0:
      raise ZeroDivisionError("Zero cannot have a negative exponent")
    base = 1 / base
    exp = - exp
  result = 1
  
  
  while exp > 0:
    
    if exp % 2 == 1:
       result *= base
      
    base *= base
      
    exp //= 2
  return result

print(power_faster(2, -2))
  
