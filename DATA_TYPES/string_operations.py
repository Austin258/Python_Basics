title = 'My name is Austini'
# print(title.capitalize()) #My name is austini
# print(title.upper()) # MY NAME IS AUSTINI
# print(title.lower()) # my name is austini
# print(title.title()) # My Name Is Austini
# print(title.swapcase()) # mY NAME IS aUSTINI
# print(title.casefold()) # my name is austini


# print(title.endswith("oi")) # False
# print(title.startswith("My")) # True
# print(title.index("is")) # 7
# print(title.count("i")) # 3
# print(title.find("na")) # 3
# print(title.rfind("i")) # 17
# print(title.rindex("i")) # 17


# print(title.isalpha()) # False
# print(title.isalnum()) # False
# print(title.isascii()) # True
# print(title.isdecimal()) # False
# print(title.isdigit()) # False
# print(title.isidentifier()) # False
# print(title.islower()) # False
# print(title.isnumeric()) # False
# print(title.isprintable()) # True
# print(title.isspace()) # False
# print(title.istitle()) # True
# print(title.isupper()) # False


# print(title.ljust(20)) # My name is Austini
# print(title.rjust(20)) # My name is Austini
# print(title.center(20)) # My name is Austini
# print(title.zfill(20)) # My name is Austini
# print(title.expandtabs(20)) # My name is Austini
# print(title.splitlines()) # ['My name is Austini']


# print(title.strip('a')) # My name is Austini
# print(title.rstrip()) # My name is Austini
# print(title.lstrip()) # My name is Austini
# print(title.replace("Austini", "Paschal")) # My name is Paschal
# print(title.split(" ")) # ['My', 'name', 'is', 'Austini']
# print(title.partition("is")) # ('My name ', 'is', ' Austini')
# print(title.rpartition("is")) # ('My name ', 'is', ' Austini')
# print(title.rsplit(" ")) # ['My', 'name', 'is', 'Austini']
# print(title.rsplit(" ", 2)) # ['My name is', 'Austini']
# print(title.removeprefix("My")) #  name is Austini
# print(title.removesuffix("Austini")) # My name is


# print("cab".translate(str.maketrans("abc", "123"))) # 312

# parts = ["I", "love", "Python"]
# print(" ".join(parts))


# print(title.encode("utf-8"))
# print(title.encode("utf-16"))
# print(title.encode("utf-32"))
# print(title.encode("ascii"))
# print(title.encode("latin-1"))
# print(title.encode("cp1252"))
# print(title.encode("utf-7"))
# print(title.encode("utf-8-sig"))
# print(title.encode("utf-16-le"))
# print(title.encode("ascii", "ignore"))

# encoded = title.encode("utf-16")
# print(encoded)
# print(encoded.decode("utf-16"))


# print("My name is {} and i am learning {}".format("Austin", "Python"))

# learning = {
#     "name" : "Austin",
#     "course" : "Python"
# }

# print("My name is {name} and i am learning {course}".format_map(learning))

# print("name" in title)
# print("name" not in title)
# print(title[:3])
# print(title[1: 5])
# print(title[3:])
# print(title[3:] > title[4:])
# print(title == "Python")
# print(title != "Python")
# print(title + " and I learn Python")

# text = "Python is fun"

# print("Py" in text)
# print("Java" in text)
# print("Java" not in text)

# print(text[0])
# print(text[1:4])
# print(text[:4])
# print(text[4:])
# print(text[-4:])

# print(text == "Python is fun")
# print(text != "Java is fun")

# print(text < "Java is fun")
# print(text > "Java is fun")
# print(text <= "Java is fun")
# print(text >= "Java is fun")

# print("apple" < "banana")
# print("apple" > "banana")
# print("apple" <= "banana")
# print("apple" >= "banana")

# print("apple" < "banana")
# print("apple" > "banana")
# print("apple" <= "banana")
# print("apple" >= "banana")

# print(len(title))
# print(min(title))
# print(max(title))
# print(sorted(title))
# print(list(title))
# print(set(title))
# print(tuple(title))
# print(list(enumerate(title)))
# print(list(reversed(title)))
# print(any(title))
# print(all(title))

# text = "Python is awesome"

# print(len(text))
# print(ord("c"))
# print(chr(99))

# print(text.__len__())
# print(ord.__doc__)
# print(chr.__doc__)
