n = [3, 5, 7]


def double_list(x):
    for i in range(0, len(x)):
        x[i] = x[i] * 2  # Replace each element with its doubled value in place.
    return x


print(double_list(n))