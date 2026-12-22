#def the_missing_number(nums: list[int], n: int):
  #count = 0
  #number = 1
  
  #while count < n:
    
  #  if number not in nums:
 #     count += 1
      
#    if count == n:
#      return number
    
 #   number += 1
#nums= [2,3,5]
#n = 1
#result = the_missing_number(nums, n)
  
  
#Q2

def the_missing_number(nums: list[int], n: int):
  count = 0
  number = 1
  
  while count <n:
    if number not in nums:
      count += 1
    if count == n:
      return number
    number += 1
nums = [2,3,5]
n = 2
result = the_missing_number(nums, n)
