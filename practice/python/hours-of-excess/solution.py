def detect_outliers(values: list, k: float) -> list:
  average = sum(values) / len(values)
  threshold = k * average

  spikes = []
  for i in range(len(values)):
    if values[i] > threshold:
      spikes.append(i)

  return spikes







  
