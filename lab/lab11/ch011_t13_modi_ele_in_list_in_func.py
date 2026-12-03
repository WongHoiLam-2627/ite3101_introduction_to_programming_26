from typing import List


def double_list(x: List[int]) -> List[int]:
    for i in range(len(x)):
        x[i] = x[i] * 2
    return x


n = [3, 5, 7]
print(double_list(n))
