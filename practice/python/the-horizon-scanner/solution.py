def next_greater_element(nums):
  result = []
  
  for i in range(len(nums)):
    greater = -1 
    for j in range(i + 1, len(nums)):
      
       if nums[j] > nums[i]:
          greater = nums[j]
          break
    result.append(greater)

  return result
