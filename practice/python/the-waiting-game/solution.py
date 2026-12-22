#def daily_temperatures(temps: list) -> list:
 # result = []
 ## for i in range(len(temps)):
  #  days = 0
    
  #  for j in range(i + 1, len(temps)):
   #   if temps[j] > temps[i]:
  #      days = j - i
  #      break
 #   result.append(days)
 # return result
      
  
  
  
  ##example 2
  
def daily_max_temperatures(temps: list) -> list:
    result = []
    for i in range(len(temps)):
      
      days = 0
      
      
      for j in range(i + 1, len(temps)):
        if temps[j] > temps[i]:
          
          days = j - i
          break
      result.append(days)
    return result
  
temps = [30,40,50,60]
print(daily_max_temperatures(temps))  



  
  
  
  
   
 






 
