def find_kth_largest(nums: list, k: int) -> int:
  sorted_nums = sorted(nums, reverse=True)
  return sorted_nums [k - 1]

sorted_nums = [3,2,1,5,6,4] 
k = 2
print(find_kth_largest(sorted_nums, k))



def find_kth_largest(nums: list, k: int) -> int:
  sorted_nums = sorted(nums, reverse=True)
  return sorted_nums [k - 1]
sorted_nums = [3,2,3,1,2,4,5,5,6]
k = 4
print(find_kth_largest(sorted_nums, k))


  
