import heapq


class RunningMedian:
  def __init__(self):
    self.lower = []  # Max-heap (negated values)
    self.upper = []  # Min-heap

  def add(self, num):
    # Insert into the appropriate heap
    if not self.lower or num <= -self.lower[0]:
      heapq.heappush(self.lower, -num)
    else:
      heapq.heappush(self.upper, num)

    # Balance heap sizes
    if len(self.lower) > len(self.upper) + 1:
      heapq.heappush(
        self.upper, -heapq.heappop(self.lower)
      )
    elif len(self.upper) > len(self.lower):
      heapq.heappush(
        self.lower, -heapq.heappop(self.upper)
      )

  def get_median(self):
    if not self.lower and not self.upper:
      return None

    if len(self.lower) > len(self.upper):
      return -self.lower[0]

    return (-self.lower[0] + self.upper[0]) / 2.0


def run_operations(operations):
  median_tracker = RunningMedian()
  results = []

  for operation in operations:
    if operation[0] == "add":
      median_tracker.add(operation[1])
      results.append(None)

    elif operation[0] == "get_median":
      results.append(median_tracker.get_median())

  return results

  
