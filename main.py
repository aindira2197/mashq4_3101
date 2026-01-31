text = "Salom Python"
print(text.swapcase())

text = "hello world"
print(text.find("world"))
print(text.count("l"))

print(text.startswith("he"))
print(text.endswith("ld"))


text = "I love Python"

print(text.replace('Python', 'Coding'))
print(text)


text = "Python123"

print(text.isalpha())
print(text.isdigit())
print(text.isalnum())
print(text.isspace())


text = "42"

print(text.zfill(5))
print(text.center(10, "-"))
print(text.ljust(10, "-"))
print(text.rjust(10, "-"))


