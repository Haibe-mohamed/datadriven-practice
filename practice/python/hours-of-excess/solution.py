#def detect_outliers(values: list, k: float) -> list:
 # average = sum(values) / len(values)
  #threshold = k * average

  #spikes = []
  #for i in range(len(values)):
   # if values[i] > threshold:
  #    spikes.append(i)

 # return spikes



##example 2
def detect_outliers(values: list, k: float) -> list:  
  average = sum(values) / len(values)
  threshold = k * average

  spikes = []
  for i in range(len(values)):
    if values[i] > threshold:
      spikes.append(i)

  return spikes


values = [40,95,30,100,35]
k = 1.5
print(detect_outliers)

 



  
