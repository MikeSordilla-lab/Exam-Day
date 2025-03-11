# Create a dictionary having a value with number data type
# Find the maximum value and display

dic = {"Age":20,"Age1":99}
lst_value = []
for i in dic.values():
    lst_value.append(i)
lst_value.sort()
max_value = lst_value[-1]

print(f"The maximum value of the dictionary is {max_value}")