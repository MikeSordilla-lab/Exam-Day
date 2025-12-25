# Create a dictionary with number keys
# Display the value of those even numbered keys

dic = {1:"Joke",2:"Mike",3:"Moke",4:"Mac"}

for key, value in dic.items():
    if key%2 == 0:
        print(value)