class MessageFormatter:
  def sort_by_case(self, text):
    lowercase = []
    uppercase = []
    other = []

    for char in text:
      if char.islower():
        lowercase.append(char)
      elif char.isupper():
        uppercase.append(char)
      else:
        other.append(char)

    return ''.join(lowercase + uppercase + other)


def sort_by_case(text):
  formatter = MessageFormatter()
  return formatter.sort_by_case(text)
  
