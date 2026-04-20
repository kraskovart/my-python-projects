def my_sum(arr):
    if len(arr) == 0:      # базовый случай: список пуст
        return 0
    return arr[0] + my_sum(arr[1:])   # рекурсивный случай

def count(list):
    if len(list) == 0:
        return 0
    return 1 + count(list[1:])

def max(list):
    if len(list) == 2:
        return list[0] if list[0] > list[1] else list[1]
    sub_max=max(list[1:])
    return list[0] if list[0] > sub_max else sub_max