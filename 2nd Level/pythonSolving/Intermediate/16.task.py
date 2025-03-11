n_lst = [[1,2,3,4,4,5],[5,5,4,4]]
min_sublist = n_lst[0]
min_number = min(min_sublist)

for sublist in n_lst:
    current_min = min(sublist)
    if current_min < min_number :
        min_number = current_min
        min_sublist = sublist
print(min_sublist)


