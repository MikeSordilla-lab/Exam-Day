# Create a dictionary
# Convert dictionary keys and values into tuple

dic = {1:"Joke",2:"Mike",3:"Moke",4:"Mac"}

key = []
value = []

for i in dic.keys():
    key.append(i)

for k in dic.values():
    value.append(k)

key_tuple = tuple(key)
value_tuple = tuple(value)

print(f"This is the tuple of keys {key_tuple}")
print(f"This is the tuple of value {value_tuple}")