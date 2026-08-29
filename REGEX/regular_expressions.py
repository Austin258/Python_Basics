import re

# # Search the string to see if it starts with "The" and ends with "Spain":
# txt = "The rain in Spain"
# x = re.search("^The.*Spain$", txt)
# if x:
#   print("YES! We have a match!")
# else:
#   print("No match")
  

# x = re.findall("[a-m]", txt)  # ['h', 'e', 'a', 'i', 'i', 'a', 'i']
# print(x)


# txt = "That will be 59 dollars"
# #Find all digit characters:
# x = re.findall("\d", txt)  # ['5', '9']
# print(x)


# txt = "hello planet"

# #Search for a sequence that starts with "he", followed by two (any) characters, and an "o": (depends on the numbers of zeros eg .. = 2, ...=3)

# x = re.findall("he..o", txt) # ['hello']
# print(x)       


# txt = "hello planet"

# #Check if the string starts with 'hello':

# x = re.findall("^hello", txt)  # Yes, the string starts with 'hello'
# if x: 
#   print("Yes, the string starts with 'hello'")
# else:
#   print("No match")
  

# txt = "hello planet"

# #Check if the string ends with 'planet':

# x = re.findall("planet$", txt)  # Yes, the string ends with 'planet'
# if x:
#   print("Yes, the string ends with 'planet'")
# else:
#   print("No match")
  
  
# txt = "heo planet"

# #Search for a sequence that starts with "he", followed by 0 or more  (any) characters, and an "o": (0 or more eg heo, helo, hello... etc)

# x = re.findall("he.*o", txt) # ['hello']

# print(x)


# txt = "hello planet"

# #Search for a sequence that starts with "he", followed by 1 or more  (any) characters, and an "o": (1 or more eg helo, hello, helnno etc)

# x = re.findall("he.+o", txt)

# print(x)


# txt = "hello planet"

# #Search for a sequence that starts with "he", followed by 0 or 1  (any) character, and an "o": (either 0 or 1 occurrence eg heo, helo, hexo, hemo)

# x = re.findall("he.?o", txt)  # []

# print(x)

#This time we got no match, because there were not zero, not one, but two characters between "he" and the "o"


# txt = "hello planet"

# #Search for a sequence that starts with "he", followed excactly 2 (any) characters, and an "o":

# x = re.findall("he.{2}o", txt) # ['hello'] specifies the exact number of occurrences

# print(x)


# txt = "The rain in Spain falls mainly in the plain!"

# #Check if the string contains either "falls" or "stays":

# x = re.findall("falls|stays", txt)   ['falls']
                                        # Yes, there is at least one match!

# print(x)

# if x:
#   print("Yes, there is at least one match!")
# else:
#   print("No match")




  


