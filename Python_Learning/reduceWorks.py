from functools import reduce

a = ["Geeks", "for", "Geeks"]
b = reduce(lambda result, current: result +" "+ current, a)
print(b)