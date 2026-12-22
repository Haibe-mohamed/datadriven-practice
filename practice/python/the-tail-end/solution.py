
class Checkpoints:
  def reset(self):
    self.stack = []
    self.min_stack = []

  def add(self, value):
    self.stack.append(value)

    if not self.min_stack or value <= self.min_stack[-1]:
      self.min_stack.append(value)

  def undo(self):
    if self.stack:
      value = self.stack.pop()

      if value == self.min_stack[-1]:
        self.min_stack.pop()

  def newest(self):
    return self.stack[-1] if self.stack else None

  def is_empty(self):
    return len(self.stack) == 0

  def lowest(self):
    return self.min_stack[-1] if self.min_stack else None


def the_tail_end(operations):
  checkpoints = Checkpoints()
  checkpoints.reset()
  results = []

  for operation in operations:
    command = operation[0]

    if command == "push":
      checkpoints.add(operation[1])
      results.append(None)

    elif command == "pop":
      value = checkpoints.newest()
      checkpoints.undo()
      results.append(value)

    elif command == "peek":
      results.append(checkpoints.newest())

    elif command == "is_empty":
      results.append(checkpoints.is_empty())

    elif command == "min":
      results.append(checkpoints.lowest())

  return results
