n = [3, 5, 7]


def double_list(x):
    for i, value in enumerate(x):
        x[i] = value * 2
    return x


print(double_list(n))
# Don't forget to return your new list!

# print(double_list(n))
