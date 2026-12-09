def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        print(f"  insert {key}: {arr}")
    return arr


if __name__ == "__main__":
    print("sort [12, 11, 13, 5, 6]:")
    print("result:", insertion_sort([12, 11, 13, 5, 6]))

    # Edge cases
    print("duplicates ->", insertion_sort([3, 1, 3, 2]))
    print("empty ->", insertion_sort([]))
