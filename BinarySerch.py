def BinarySearch(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]

        if guess == key:
            return mid
        elif guess > key:
            high = mid - 1
        else:
            low = mid + 1
    return None

my_list = [1, 7, 2, 6, 3, 9]
print(BinarySearch(my_list, 7))
print(BinarySearch(my_list, -2))