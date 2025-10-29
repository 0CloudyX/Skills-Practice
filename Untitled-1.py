def is_symmetrical_title(title):
  titleStart = 0
  titleEnd  = len(title)- 1

  while titleStart <= titleEnd:
    if title[titleStart] != title[titleEnd]:
      return False
    titleStart += 1
    titleEnd -= 1
  return True  
  
print(is_symmetrical_title("A Santa at NASA"))
print(is_symmetrical_title("Social Media")) 
