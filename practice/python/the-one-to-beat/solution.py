#def running_peak(nums: list[int]) -> list[int]:

  #if not nums:
  #  return []

 # result = []
  #peak = nums[0]

  #for num in nums:
   # peak = max(peak, num)
   # result.append(peak)

  #return result

######

#def running_peak(nums: list[int]) -> list[int]:

 # if not nums:
    #return []

  #result = []
  #peak = nums[0]

  #for num in nums:
   # peak = max(peak, num)
   # result.append(peak)

  #return result


#nums = [3, 1, 4, 1, 5, 9]

#print(running_peak(nums))
############################


def running_peak(nums: list[int]) -> list [int]:
  if not nums:
    return []
  
  results = []
  peak = nums[0]
   
  for num in nums:
    peak = max(peak, num)
    results.append(peak)

  return results


nums = [-5,-1, -8]

print(running_peak(nums))
