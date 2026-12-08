# Now, with the right data
with open("input.txt") as f:
    data = f.read()
    input_data = data.strip()
    input_data = list(input_data.split(sep="\n"))

final_input = []

for element in input_data:
    final_input.append(int(element))

my_dict = {}
for i in final_input:
    if i in my_dict:
        my_dict[i] += 1
    else:
        my_dict[i] = my_dict.get(i, 1)

# https://docs.python.org/3/howto/sorting.html#key-functions

# instead of lambda you could also do:
# def sort_by_value(item):
# return item[1]

# had to look up this and positional and keyword argument * / again
# https://docs.python.org/3/builtins/functions.html#sorted
my_dict_sort = sorted(
    my_dict.items(), key=lambda item: item[1], reverse=True
)  # sort by value

one, two, three = my_dict_sort[0][0], my_dict_sort[1][0], my_dict_sort[2][0]
result = one * two * three
print(result)
