# Get five number from the user store it in a list
# Add all the number inside the list

num_lst = []
for i in range(5):
   num = int(input("Enter a number: "))
   num_lst.append(num)
print(num_lst)
new_list = sum([i for i in num_lst])
print(new_list)