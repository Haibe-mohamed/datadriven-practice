#def max_depth(root) -> int:
  
 # if root is None:
 #   return 0

 # left_depth = max_depth(root["left"])
 # right_depth = max_depth(root["right"])

  #return 1 + max(left_depth, right_depth)


def max_depth(root) -> int:
  if root is None:
    return 0

  left_depth = max_depth(root["left"])
  right_depth = max_depth(root["right"])

  return 1 + max(left_depth, right_depth)


# Create the tree outside the function
root = {
  "val":1,
    "left": None,
    "right":{"val":2,
      "left":None,
      "right":None,
    }
 }
print(max_depth(root))




  
