def the_mirror_test(s: str):
  cleaned = ''.join(char. lower() for char in s if char.isalnum())
  return cleaned == cleaned[::-1]
s = 'race a car'
print(the_mirror_test('race a car'))
  
