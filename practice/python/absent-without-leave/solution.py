def find_missing_ranges(nums: list, lower: int, upper: int) -> list:
  result = []
  prev = lower - 1
  
  for num in nums: 
    if num > prev + 1:
      result.append([prev + 1, num - 1])
    prev = num
    
  if prev < upper:
    result.append((prev + 1, upper))
  return result


# Example 1
#nums = [0,1,3,50,75]
#lower = 0
#upper = 99

#print(find_missing_ranges(nums, lower, upper))




nums = []
lower = 1
upper = 5

print(find_missing_ranges(nums, lower, upper))
