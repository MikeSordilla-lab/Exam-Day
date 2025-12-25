# Create a dictionary
# Get the total length of all values of a string values

dic = {1:"Joke",2:"Mike",3:"Moke",4:"Mac"}

key_total = 0
for i in dic.values():
    key_total += len(i)

print(f"Total {key_total}")