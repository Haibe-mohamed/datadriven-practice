def is_valid_bst(tree: dict, root_name: str) -> bool:

  def check(node_name, minimum, maximum):
    if node_name is None:
      return True

    node = tree[node_name]
    value = node["val"]

    if value <= minimum or value >= maximum:
      return False

    return (
      check(node["left"], minimum, value)
      and
      check(node["right"], value, maximum)
    )

  return check(root_name, float("-inf"), float("inf"))
