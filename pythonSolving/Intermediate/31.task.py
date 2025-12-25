# Get 10 number from the user
# Print the Min, Max, and the Ending number to user

num_lst = []
for i in range(10):
    num = int(input(f"{i+1}. Enter a number: "))
    num_lst.append(num)

min_num = min(num_lst)
max_num = max(num_lst)
ending_num = num_lst[-1]
starting_num = num_lst[0]

print(num_lst)
print(f"This the Maximum number from the list {max_num}")
print(f"This the Minimum number from the list {min_num}")
print(f"This the Starting number inputed {starting_num}")
print(f"This the Ending number inputed {ending_num}")