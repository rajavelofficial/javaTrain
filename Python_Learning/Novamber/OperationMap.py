fruits = ["apple", "mango", "pineapple"]
res = list(map(str.upper, fruits))
print(res)

#Extracting first charcter from string
res = list(map(lambda s:s[0], fruits))
print(res)

#Remove the whitespace from string
print()
car = ["  BMW  ", "  TOYATO  ", "  MAHINDHRA  "]
print("Before Operation :")
res = list(map(lambda x : x , car))
print(res)
print()

print("After Operation :")
res = list(map(str.strip, car))
print(res)