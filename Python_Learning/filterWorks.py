def starts_a(word):
    return word.startswith("a")

li = ["apple", "banana", "Cucumber", "avacado", "apricort"]
result = filter(starts_a, li)
print(list(result))