from typing import List


def list_extender(lst: List[int]) -> List[int]:
    lst.append(9)
    return lst


n = [3, 5, 7]
print(list_extender(n))

# Add your function here


# print(list_extender(n))
