n = [3, 5, 7]


def double_list(x):
    for i, value in enumerate(x):
        # Replace each element with its doubled value in place.
        x[i] = value * 2
    return x


print(double_list(n))
