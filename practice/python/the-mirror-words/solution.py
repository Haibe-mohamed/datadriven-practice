#def reverse_each_word(sentence):

  #return






def mirror_words(sentence: str) -> str:
  return " ".join(word[::-1] for word in sentence.split(" "))

#sentence = "hello world"
#print(mirror_words(sentence))


###example 2

def mirror_words(sentence: str) -> str:
  return " ".join(word[::-1] for word in sentence.split(" "))


sentence = "MOHAMED IS HANDSOME FELLA"
print(mirror_words(sentence))
