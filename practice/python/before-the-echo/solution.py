
def longest_clean_run(views):
  seen = set()
  left = 0
  longest = 0

  for right in range(len(views)):
    while views[right] in seen:
      seen.remove(views[left])
      left += 1

    seen.add(views[right])
    longest = max(longest, right - left + 1)

  return longest
